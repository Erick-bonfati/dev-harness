# PROJECT_CONTEXT.md — Adaptador do Projeto

> Copie este arquivo para a raiz do seu projeto (como `PROJECT_CONTEXT.md` ou mescle no `AGENTS.md` local do repositório) e preencha apenas o que é específico deste repositório.

---

## 1. Identidade e Stack
- **Nome do projeto:** `<nome>`
- **Objetivo (1-2 frases):** `<o que o sistema faz>`
- **Linguagem / Runtime:** `<ex.: TypeScript 5 + Node 22 / Python 3.12 / Go 1.23>`
- **Frameworks principais:** `<ex.: Next.js, FastAPI, Spring Boot>`
- **Banco de dados / Infra:** `<ex.: PostgreSQL + Prisma / SQLite / N/A>`

## 2. Comandos Executáveis (Fonte da Verdade)
> Preencha os comandos exatos usados no `harness.config.json`.
- **Instalar dependências:** `<ex.: pnpm install / uv sync>`
- **Lint / Format:** `<ex.: pnpm lint / ruff check .>`
- **Typecheck:** `<ex.: pnpm typecheck / mypy .>`
- **Testes unitários:** `<ex.: pnpm test / pytest>`
- **Build:** `<ex.: pnpm build>`

## 3. Arquitetura e Mapa de Pastas
- `src/<modulo-a>/` — `<responsabilidade>`
- `src/<modulo-b>/` — `<responsabilidade>`
- `tests/` — `<onde vivem os testes e convenção de nomes>`

## 4. Internacionalização (i18n)
- **Este projeto usa i18n?** `Não` *(mude para `Sim` se usar)*
- **Idiomas suportados:** `<ex.: pt-BR, en-US, es-ES>`
- **Diretório de traduções:** `<ex.: src/locales>`
- **Biblioteca / padrão:** `<ex.: i18next — usar t('chave'), proibido texto hardcoded na UI>`

## 5. Regras Específicas deste Repositório
- **SEMPRE:** `<ex.: validar payloads de entrada com Zod/Pydantic na camada de borda>`
- **PERGUNTE ANTES:** `<ex.: alterar migrations em prisma/migrations/>`
- **NUNCA:** `<ex.: importar módulos de infra diretamente na camada domain/>`

## 6. Exemplo Canônico de Padrão (Opcional — máx. 15 linhas)
*(Cole aqui 1 exemplo curto de como este projeto trata erros, logs ou testes, para o agente imitar o idioma local sem adivinhar.)*
