# Dev Harness para Claude Code

Mesmo processo do harness Gemini/Antigravity, implementado com os recursos nativos do Claude Code.

## Instalação

```bash
python claude/install.py --dry-run   # prévia
python claude/install.py             # instala ou atualiza em ~/.claude
python claude/install.py --uninstall # remove só o que o harness colocou
```

Opções: `--no-hooks`, `--config-dir`, `--offers-dir` (pasta do motor usado por `find-offers`, padrão `~/harness-ofertas`). Requer Python 3.10+ e Git. Os arquivos são **copiados**: rode o instalador de novo após alterar o repositório. Seu `settings.json` e seu `CLAUDE.md` são preservados (com backup em `~/.claude/backups/`).

## Como cada peça foi traduzida

| Gemini / Antigravity | Claude Code |
|---|---|
| `AGENTS.md` | `claude/CLAUDE.md`, importado pelo `~/.claude/CLAUDE.md` |
| `models.config.json` | `model` no frontmatter de cada subagente (`claude/agents/`) |
| 11 + 3 skills | 14 skills em `claude/skills/` |
| Revisores montados na hora | 5 subagentes revisores somente leitura + sintetizador |
| Subagente `browser` | `harness-browser-qa` (Chrome DevTools MCP ou navegador do Claude) |
| `hooks.json` (`run_command`) | hooks em `settings.json` para `Bash` e `PowerShell` |
| `mark_gate.sh`, `run_gate.sh`, `release_version.sh` | `harness.py pass/verify/gate/release` (Python, roda no Windows) |
| `PROJECT_CONTEXT.md` | o mesmo, importado por um `CLAUDE.md` no projeto |

Modelos: `haiku` (exploração, testes, i18n), `sonnet` (navegador), modelo da sessão (implementação) e `opus` (arquitetura, lógica, segurança, síntese).

**Fonte única compartilhada com o Gemini:** `rules/`, `templates/`, `knowledge/`, `scripts/check_*.py`, as rubricas de revisão e o protocolo de worktrees.

## Diferenças de comportamento

- O carimbo do gate é um hash do **conteúdo** do código: `git add` e commits atômicos sucessivos não o expiram; qualquer edição expira. Arquivo staged diferente do revisado bloqueia o commit.
- `git commit -n` também é bloqueado.
- A skill `code-review` substitui o `/code-review` embutido do Claude Code.
- O hook lê o texto do comando: ele é um trilho, não uma barreira de segurança. Para valer fora do Claude, use `templates/git-hooks/pre-commit`.

## Uso num projeto

Abra o Claude Code no projeto e peça `/project-bootstrap`. Depois é só pedir a feature; o fluxo segue pelas skills e o commit só passa com os carimbos.

## Testes

```bash
python -m unittest discover -b -s claude/tests
```
