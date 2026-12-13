# Regras de Aprendizado Contínuo (Compatível com Obsidian)

O harness não é estático: cada projeto, bug resolvido e padrão bem-sucedido alimenta a base de conhecimento para evitar repetir erros e acelerar os próximos projetos.

---

## 1. Quando Registrar um Aprendizado (Gatilhos)

Acione a skill `learning` sempre que acontecer qualquer um destes eventos:
- Um **bug não-trivial** foi resolvido (principalmente bugs de ambiente, edge cases, integrações ou regressões em código compartilhado).
- Um **padrão de arquitetura ou código** funcionou excepcionalmente bem e deve ser replicado.
- Uma **validação nova** foi descoberta (ex.: um check que pegou um problema antes de ir para produção).
- Um **projeto ou marco de versão** foi concluído (retrospectiva curta: o que deu certo, o que travou, o que melhorar no harness).

---

## 2. Estrutura do Vault (`knowledge/` — Compatível com Obsidian)

Todas as notas seguem Markdown puro com **YAML frontmatter**, **tags** e **`[[wikilinks]]`** para abrir diretamente como um Vault no Obsidian (ou sincronizar com um Vault existente):

- `knowledge/bugs/` — Causas raiz, sintomas, soluções e como prevenir.
- `knowledge/padroes/` — Padrões arquiteturais, snippets e receitas reutilizáveis.
- `knowledge/validacoes/` — Checks, regras de QA, armadilhas de i18n/segurança/browser.
- `knowledge/projetos/` — Diário técnico e lições por projeto.
- `knowledge/estudos/` — Notas estruturadas e idempotentes de estudos (skill `study-note`).

---

## 3. Ciclo de Promoção (Aprendizado → Regra do Harness)

Nem todo aprendizado vira regra global (para não inflar `AGENTS.md`):
- **1ª ocorrência:** salvar nota em `knowledge/` (consulta sob demanda).
- **2ª ocorrência (ou risco crítico de segurança/perda de dados):** promover para **1 linha objetiva** em `rules/*.md`, em uma `SKILL.md` ou como **checagem determinística** em `scripts/run_gate.sh` / linter.
- Sempre cite a nota de origem (`knowledge/...`) ao promover uma regra.
