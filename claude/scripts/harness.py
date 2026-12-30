#!/usr/bin/env python3
"""
Dev Harness CLI for Claude Code (cross-platform port of mark_gate.sh, run_gate.sh
and release_version.sh).

  harness.py pass <deslop|code-review> [repo]   stamp a mandatory stage
  harness.py verify [repo]                      check both stamps for the current code
  harness.py reset [repo]                       drop the stamps
  harness.py diff [repo]                        write the full diff for the reviewers
  harness.py gate [repo]                        run the deterministic pipeline
  harness.py release <patch|minor|major> [repo] [--dry-run]
"""

from __future__ import annotations

import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

STAGES = ("deslop", "code-review")
STATE_DIR = ".harness-state"
SENSITIVE_FILE = re.compile(r"(^|/)\.env(\..+)?$|\.(pem|key)$")
SENSITIVE_ALLOWED = re.compile(r"\.env\.(example|sample|template)$")


class HarnessError(Exception):
    pass


def git(repo: Path, *args: str, env: dict[str, str] | None = None) -> str:
    proc = subprocess.run(
        ["git", "-C", str(repo), "-c", "core.quotepath=off", *args],
        capture_output=True,
        env=env,
        check=False,
    )
    if proc.returncode != 0:
        detail = proc.stderr.decode("utf-8", errors="replace").strip()
        raise HarnessError(f"git {' '.join(args)}: {detail}")
    return proc.stdout.decode("utf-8", errors="replace")


def repo_root(path: str | Path) -> Path | None:
    try:
        return Path(git(Path(path), "rev-parse", "--show-toplevel").strip())
    except (HarnessError, OSError):
        return None


def require_repo(path: str) -> Path:
    repo = repo_root(path)
    if repo is None:
        raise HarnessError(f"Diretório não é um repositório Git: {path}")
    return repo


def is_harness_managed(repo: Path) -> bool:
    markers = ("harness.config.json", "PROJECT_CONTEXT.md", STATE_DIR)
    return any((repo / marker).exists() for marker in markers)


def state_dir(repo: Path) -> Path:
    path = repo / STATE_DIR
    path.mkdir(exist_ok=True)
    # Self-ignored so the state never reaches a commit, whatever the project's .gitignore says.
    ignore = path / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*\n", encoding="utf-8")
    return path


def snapshot(repo: Path, work: Path) -> dict[str, str]:
    """Stage the whole working tree into a throwaway index, leaving the real one untouched."""
    index = work / "index"
    real_index = Path(git(repo, "rev-parse", "--git-path", "index").strip())
    if not real_index.is_absolute():
        real_index = repo / real_index
    if real_index.exists():
        shutil.copy2(real_index, index)
    env = {**os.environ, "GIT_INDEX_FILE": str(index)}
    git(repo, "add", "-A", env=env)
    git(repo, "rm", "--cached", "-r", "-q", "--ignore-unmatch", STATE_DIR, env=env)
    return env


def compute_fingerprint(repo: Path) -> str:
    """
    Hash of the working tree content only. Staging files or committing part of the
    reviewed changes keeps it stable; editing any file changes it.
    """
    with tempfile.TemporaryDirectory() as tmp:
        return git(repo, "write-tree", env=snapshot(repo, Path(tmp))).strip()


def stale_staged_files(repo: Path) -> list[str]:
    """Files whose staged content differs from the reviewed working tree."""
    staged = set(git(repo, "diff", "--cached", "--name-only").splitlines())
    unstaged = set(git(repo, "diff", "--name-only").splitlines())
    return sorted(staged & unstaged)


def load_state(repo: Path) -> dict:
    state_file = repo / STATE_DIR / "review_gate.json"
    if not state_file.exists():
        return {"stages": {}}
    try:
        data = json.loads(state_file.read_text(encoding="utf-8"))
        if isinstance(data.get("stages"), dict):
            return data
    except (ValueError, AttributeError):
        pass
    raise HarnessError(f"{state_file} está inválido; rode 'harness.py reset'.")


def gate_problems(repo: Path) -> list[str]:
    stages = load_state(repo)["stages"]
    current = compute_fingerprint(repo)
    problems = []
    for stage in STAGES:
        info = stages.get(stage)
        if not info or info.get("status") != "passed":
            problems.append(f"{stage} não aprovado")
        elif info.get("fingerprint") != current:
            problems.append(f"{stage} expirado (código alterado após a aprovação)")
    stale = stale_staged_files(repo)
    if stale:
        problems.append(
            "conteúdo staged diferente do revisado (rode 'git add' de novo): " + ", ".join(stale)
        )
    return problems


def cmd_pass(stage: str, path: str) -> int:
    if stage not in STAGES:
        raise HarnessError(f"Etapa inválida: '{stage}'. Use 'deslop' ou 'code-review'.")
    repo = require_repo(path)
    state_file = state_dir(repo) / "review_gate.json"
    data = load_state(repo)
    fingerprint = compute_fingerprint(repo)
    data["stages"][stage] = {
        "status": "passed",
        "fingerprint": fingerprint,
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    }
    state_file.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] Gate carimbado: {stage} = passed (fingerprint {fingerprint[:12]})")
    return 0


def cmd_verify(path: str) -> int:
    problems = gate_problems(require_repo(path))
    if problems:
        print("[BLOQUEADO] Gate pré-commit incompleto para o código atual:")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("[PASS] Gate verificado: deslop + code-review aprovados para o código atual.")
    return 0


def cmd_reset(path: str) -> int:
    (require_repo(path) / STATE_DIR / "review_gate.json").unlink(missing_ok=True)
    print("[OK] Carimbo de gate limpo.")
    return 0


def cmd_diff(path: str) -> int:
    repo = require_repo(path)
    with tempfile.TemporaryDirectory() as tmp:
        env = snapshot(repo, Path(tmp))
        diff = git(repo, "diff", "--cached", env=env)
        stat = git(repo, "diff", "--cached", "--stat", env=env)
    target = state_dir(repo) / "review.diff"
    target.write_text(diff, encoding="utf-8")
    print(stat.rstrip() or "(sem alterações)")
    print(f"[OK] Diff completo (inclui arquivos novos): {target}")
    return 0


def find_bash() -> str | None:
    if os.name != "nt":
        return shutil.which("bash")
    # Prefer the bash shipped with Git; a bare 'bash' on Windows may resolve to WSL.
    git_exe = shutil.which("git")
    if git_exe:
        for parent in Path(git_exe).resolve().parents:
            for candidate in (parent / "bin" / "bash.exe", parent / "usr" / "bin" / "bash.exe"):
                if candidate.exists():
                    return str(candidate)
    return None


def run_command(command: str, cwd: Path) -> bool:
    bash = find_bash()
    argv = [bash, "-c", command] if bash else command
    return subprocess.run(argv, cwd=cwd, shell=bash is None, check=False).returncode == 0


def cmd_gate(path: str) -> int:
    project = Path(path).resolve()
    config_file = project / "harness.config.json"
    if not config_file.exists():
        raise HarnessError(f"harness.config.json não encontrado em: {project}")
    config = json.loads(config_file.read_text(encoding="utf-8"))
    commands = config.get("commands", {})
    block_missing = config.get("gate", {}).get("block_on_missing_commands", False)
    failed = False

    print(f"=== Dev Harness Gate — {config.get('project_name') or project.name} ===")

    if repo_root(project):
        staged = git(project, "diff", "--cached", "--name-only", "--diff-filter=d").splitlines()
        secrets = [
            name for name in staged
            if SENSITIVE_FILE.search(name) and not SENSITIVE_ALLOWED.search(name)
        ]
        if secrets:
            failed = True
            print(f"[FAIL] secrets — arquivos sensíveis staged: {', '.join(secrets)}")
        else:
            print("[PASS] secrets — nenhum arquivo .env/.pem/.key staged")

    steps = (
        ("lint", True),
        ("typecheck", False),
        ("test_unit", True),
        ("test_integration", False),
        ("build", False),
    )
    for name, required in steps:
        command = commands.get(name)
        if not command:
            if required and block_missing:
                failed = True
                print(f"[FAIL] {name} — comando não configurado")
            else:
                print(f"[SKIP] {name} — não configurado")
            continue
        print(f"---> [{name}] {command}", flush=True)
        passed = run_command(command, project)
        failed = failed or not passed
        print(f"[{'PASS' if passed else 'FAIL'}] {name}", flush=True)

    i18n = config.get("i18n", {})
    if i18n.get("enabled"):
        checker = Path(__file__).with_name("check_i18n.py")
        if not checker.exists():
            checker = Path(__file__).resolve().parents[2] / "scripts" / "check_i18n.py"
        argv = [sys.executable, str(checker), str(project / i18n.get("locales_dir", "src/locales"))]
        if i18n.get("base_locale"):
            argv += ["--base", i18n["base_locale"]]
        print("---> [i18n]", flush=True)
        failed = subprocess.run(argv, check=False).returncode != 0 or failed
    else:
        print("[SKIP] i18n — desativado no projeto")

    print(f"=== RESULTADO DO GATE: {'BLOQUEADO' if failed else 'APROVADO'} ===")
    return 1 if failed else 0


def cmd_release(bump: str, path: str, dry_run: bool) -> int:
    if bump not in ("patch", "minor", "major"):
        raise HarnessError("Use: release <patch|minor|major> [repo] [--dry-run]")
    repo = require_repo(path)
    if git(repo, "status", "--porcelain").strip():
        raise HarnessError("Working tree não está limpo. Commite antes de criar versão.")

    tags = git(repo, "tag", "-l", "v[0-9]*.[0-9]*.[0-9]*", "--sort=-v:refname").split()
    last = tags[0] if tags else None
    major, minor, patch = (int(part) for part in (last or "v0.0.0")[1:].split("-")[0].split("."))
    if bump == "major":
        major, minor, patch = major + 1, 0, 0
    elif bump == "minor":
        minor, patch = minor + 1, 0
    else:
        patch += 1
    next_tag = f"v{major}.{minor}.{patch}"

    revision = [f"{last}..HEAD"] if last else []
    commits = git(repo, "log", *revision, "--pretty=format:- %s (%h)").strip()
    if not commits:
        raise HarnessError(f"Nenhum commit novo desde {last}.")

    today = datetime.date.today().isoformat()
    print(f"Versão atual: {last or 'v0.0.0'}\nPróxima versão: {next_tag} ({today})\n\n{commits}")
    if dry_run:
        print("\n[DRY-RUN] Nada foi alterado.")
        return 0

    changelog = repo / "CHANGELOG.md"
    content = changelog.read_text(encoding="utf-8") if changelog.exists() else "# Changelog\n"
    if not content.startswith("# "):
        content = f"# Changelog\n\n{content}"
    header, _, rest = content.partition("\n")
    entry = f"## {next_tag} ({today})\n\n{commits}\n\n"
    changelog.write_text(f"{header}\n\n{entry}{rest.lstrip()}", encoding="utf-8")

    git(repo, "add", "CHANGELOG.md")
    git(repo, "commit", "-m", f"chore(release): {next_tag}")
    git(repo, "tag", "-a", next_tag, "-m", f"Release {next_tag}")
    print(f"\n[OK] {next_tag} criada localmente. Publicar (só com aprovação): git push && git push --tags")
    return 0


def main(argv: list[str]) -> int:
    dry_run = "--dry-run" in argv
    args = [arg for arg in argv if arg != "--dry-run"]
    action, rest = (args[0], args[1:]) if args else ("", [])

    def arg(index: int, default: str = ".") -> str:
        return rest[index] if len(rest) > index else default

    try:
        if action == "pass" and rest:
            return cmd_pass(rest[0], arg(1))
        if action == "release" and rest:
            return cmd_release(rest[0], arg(1), dry_run)
        simple = {"verify": cmd_verify, "reset": cmd_reset, "diff": cmd_diff, "gate": cmd_gate}
        if action in simple:
            return simple[action](arg(0))
    except (HarnessError, ValueError) as error:
        print(f"[ERRO] {error}", file=sys.stderr)
        return 1
    print(__doc__, file=sys.stderr)
    return 1


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    os.environ.setdefault("PYTHONUTF8", "1")
    raise SystemExit(main(sys.argv[1:]))
