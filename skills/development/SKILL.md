---
name: development
description: >-
  Use this skill when implementing new features, refactoring existing modules,
  or applying planned code changes following Vertical Slice + Functional Core /
  Imperative Shell architecture, business rules, conditional i18n, and writing
  unit tests alongside production code.
---

# Skill: Desenvolvimento Limpo e Incremental

Transforma requisitos e regras de negócio em código modular, simples, seguro e acompanhado de **testes unitários escritos junto com cada unidade**.

Consulte `rules/arquitetura.md`, `rules/qualidade-codigo.md` e `rules/seguranca.md`.

---

## Pré-requisitos
- Briefing da `investigation` pronto (incluindo *blast radius* se tocar código compartilhado e regras `RN-XX` de `docs/BUSINESS_RULES.md`).
- Qualquer item `PERGUNTE ANTES` aprovado pelo usuário.

---

## Passos Obrigatórios

1. **Desenho Arquitetural Antes de Codar (`rules/arquitetura.md`):**
   - **Projetos novos:** organize por **Vertical Slice** (por feature/caso de uso), separando o **Functional Core** (regras puras testáveis sem I/O) do **Imperative Shell** (rotas, DB, UI nas bordas).
   - **Projetos existentes:** respeite os padrões locais de `PROJECT_CONTEXT.md`.
   - **Locais compartilhados:** siga a Regra da Terceira Ocorrência; só altere `shared/`/`core/` com todos os consumidores mapeados.

2. **Implementar + Escrever Testes Unitários Junto (Ciclo Curto):**
   - Construa em passos pequenos (núcleo puro → borda I/O → UI).
   - **Para cada unidade/regra de negócio implementada, escreva e rode os testes unitários imediatamente** (usando a skill `testing`) — não deixe testes para o final.
   - **Padrão de idioma e comentários (obrigatório em projetos desenvolvidos):** escreva todos os nomes de funções, classes, arquivos, variáveis, migrations, tabelas/colunas de banco e comentários em **inglês**; adicione comentários objetivos em inglês sobre conjuntos complexos de funções para facilitar a leitura de futuros agentes.
   - Valide entradas nas fronteiras, trate erros explicitamente (nunca `catch` vazio) e evite `any` / casts forçados.

3. **Checagem Condicional de i18n:**
   - Se i18n estiver ativo no projeto: zero textos visíveis hardcoded; adicione as novas chaves em todos os idiomas com placeholders idênticos e rode `scripts/check_i18n.py`.

4. **Transição Obrigatória de Qualidade:**
   - Lint + typecheck + testes unitários **verdes**.
   - Se houver UI/Web → passe para **`browser-testing`**.
   - Em seguida → **`deslop`** → **`code-review`** → **`git-commit`**.
