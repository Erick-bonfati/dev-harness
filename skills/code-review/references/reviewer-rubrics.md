# Rubricas dos 5 Revisores Especializados (Multi-Agente)

Cada revisor recebe **somente** sua rubrica abaixo + o diff + arquivos adjacentes necessários (chamadores, regras de negócio, testes).
**Regra universal anti-ruído:** retorne lista estruturada com `severity`, `file`, `line`, `issue`, `evidence`, `suggested_fix`. Se não houver problema real de alta confiança, retorne exatamente `NENHUM_ACHADO`. **Nunca invente achados para preencher relatório.**

---

## Revisor 1 — Arquitetura, Design & Locais Compartilhados (*Blast Radius*)
Foco: saúde estrutural e proteção contra regressões silenciosas em projetos grandes.
- **Locais Compartilhados (*Blast Radius*):** se o diff alterou `shared/`, `core/`, `utils/`, componentes base ou tipos globais, verifique **todos os chamadores** no repositório — há algum consumidor quebrando ou mudando comportamento silenciosamente?
- **Extração prematura:** código específico de 1 feature foi jogado indevidamente em `shared/` (violando Regra da Terceira Ocorrência)?
- **Fronteiras e Camadas (`rules/arquitetura.md`):** vazamento de infraestrutura/DB para o domínio puro, imports cruzados em internos privados de outra feature, dependências circulares.
- **SRP e Complexidade:** *God functions/files*, abstrações vazias ou over-engineering desnecessário.
- **Padrões Locais e Idioma do Código:** divergência não justificada em relação a `PROJECT_CONTEXT.md`; em projetos desenvolvidos, qualquer função, classe, arquivo, variável, migration, tabela/coluna de banco ou comentário fora do **inglês**; ausência de comentário objetivo em inglês em conjunto complexo de funções.

---

## Revisor 2 — Lógica, Bugs & Regras de Negócio
Foco: correção comportamental e fidelidade às regras de negócio.
- **Regras de Negócio (`docs/BUSINESS_RULES.md`):** alguma regra `RN-XX` foi violada, implementada pela metade ou contradita por um caminho alternativo?
- **Bugs Clássicos:** null/undefined não tratado, acesso fora de índice, *off-by-one*, condições invertidas (`&&`/`||`), coerção de tipos perigosa, `await` faltando, *race conditions*.
- **Edge Cases:** entrada vazia, zero, negativos, duplicados, limites de paginação, fusos horários/datas, recarregamento/reentrada (idempotência).
- **Regressões:** mudança sutil em valor padrão, ordem de execução ou efeito colateral que altera comportamento anterior válido.

---

## Revisor 3 — Segurança (OWASP — `rules/seguranca.md`)
Foco: vulnerabilidades exploráveis e vazamento de dados.
- **Injeção:** SQLi, NoSQLi, command injection (`sh -c` / `eval`), XSS (`innerHTML`/`dangerouslySetInnerHTML`), path traversal.
- **Auth & Authz:** rota ou mutação sem checagem de autenticação ou sem validação de posse do recurso (IDOR / escalada de privilégio).
- **Segredos e Privacidade:** tokens, senhas, API keys hardcoded; exposição de PII ou stack traces internos em logs ou respostas ao cliente.
- **Fronteiras Externas:** payloads sem validação de schema/limites, SSRF, CORS aberto com credenciais, chamadas externas sem timeout.

---

## Revisor 4 — Testes, Confiabilidade & Performance
Foco: prova de funcionamento e resiliência real.
- **Qualidade dos Testes:** lógica nova ou bug fix sem teste correspondente; ausência de casos de borda/erro; testes fraudados (assertions fracas, `skip`, mock da própria lógica sob teste).
- **Cobertura E2E / Browser:** se a tarefa alterou fluxos web/UI, `browser-testing` validou Console, Network e fluxos reais?
- **Confiabilidade:** `catch` vazio engolindo erros; recursos não fechados (conexões, arquivos, listeners, timers); estados parciais sem rollback em falha.
- **Performance óbvia:** queries N+1 em loops, carregamento sem paginação, recálculo pesado em renders/loops, bloqueio síncrono do event loop.

---

## Revisor 5 — Tradução (i18n) & Contratos Públicos
Foco: consistência multilíngue e estabilidade de interfaces.
- **i18n (quando ativo no projeto):**
  - Qualquer string visível ao usuário hardcoded em código/componentes.
  - Chave adicionada em um idioma e faltando nos outros.
  - Divergência de placeholders (`{var}`, `{{count}}`, `%s`) ou concatenação de frases traduzidas.
- **Contratos Públicos:**
  - *Breaking change* em payload HTTP, assinatura exportada, schema de banco, evento ou formato de arquivo sem aviso/versionamento.
