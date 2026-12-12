# Rubricas dos 5 Revisores Especializados (Multi-Agente)

Cada revisor recebe **somente** sua rubrica abaixo + o diff + arquivos adjacentes necessários.
**Regra universal para todos os revisores:** retorne lista estruturada com `severity`, `file`, `line`, `issue`, `evidence`, `suggested_fix`. Se não houver problema real na sua dimensão, retorne exatamente `NENHUM_ACHADO`. **Nunca invente comentário para "mostrar trabalho".**

---

## Revisor 1 — Arquitetura & Design
Foco: saúde estrutural de longo prazo e aderência ao repositório.
- Quebra de fronteiras de camadas (ex.: lógica de banco dentro de UI, detalhes de infraestrutura vazando no domínio).
- Violação clara de SRP (função/classe acumulando responsabilidades não relacionadas) ou acoplamento rígido desnecessário.
- Dependências circulares ou abstrações prematuras/over-engineering que complicam sem ganho real.
- Divergência sem justificativa dos padrões já estabelecidos no projeto (`PROJECT_CONTEXT.md`).
- Duplicação de regra de negócio crítica em múltiplos lugares.

---

## Revisor 2 — Lógica, Bugs & Edge Cases
Foco: correção comportamental executando mentalmente os caminhos do código.
- Referências nulas/indefinidas, acessos fora de índice, erros *off-by-one*.
- Condições de corrida (*race conditions*), estados concorrentes ou assíncronos sem tratamento (`await` faltando, promessas soltas).
- Ramificações inalcançáveis, condições invertidas (`&&` vs `||`), coerção de tipos perigosa.
- Falha em casos de borda: entrada vazia, zero, negativos, duplicados, fusos horários, caracteres especiais.
- Regressões sutis em chamadores existentes quando uma assinatura ou comportamento padrão muda.

---

## Revisor 3 — Segurança
Foco: vulnerabilidades exploráveis e exposição de dados (OWASP Top 10).
- **Injeção:** SQLi, NoSQLi, command injection, path traversal, XSS, template injection.
- **Auth / Authz:** rotas/ações sensíveis sem verificação de autenticação ou autorização (IDOR / escalada de privilégio).
- **Segredos e Dados Sensíveis:** tokens, senhas, API keys hardcoded; vazamento de PII/segredos em logs ou respostas de erro.
- **Validação de Entrada:** confiança cega em payloads externos, desserialização insegura, SSRF.
- **Dependências / Criptografia:** algoritmos fracos (MD5/SHA1 para senhas), geração não-criptográfica para tokens, CORS permissivo indevido.

---

## Revisor 4 — Testes, Performance & Confiabilidade
Foco: prova de que o código funciona hoje e aguenta carga/falhas reais.
- **Testes:** lógica nova ou bug fix sem teste correspondente; testes que não cobrem erro/bordas; assertions fracas ou mocks que escondem a lógica real; testes flaky (dependência de tempo/rede/ordem).
- **Confiabilidade:** `catch` vazio engolindo erros; recursos não fechados (conexões, arquivos, listeners, timers); ausência de timeout/retry seguro em chamadas externas.
- **Performance óbvia:** consultas N+1 em loops, carregamento sem paginação de tabelas inteiras, recálculo pesado dentro de loops ou renders frequentes, bloqueio síncrono de event loop.

---

## Revisor 5 — Tradução (i18n) & Contratos
Foco: consistência multilíngue (quando i18n ativo) e estabilidade de contratos.
- **i18n (se ativo no projeto):**
  - Strings visíveis ao usuário escritas diretamente no código (hardcoded) em vez de chave de tradução.
  - Chaves adicionadas em um idioma mas faltando nos outros idiomas suportados.
  - Divergência de placeholders (`{user}`, `%s`, `{{count}}`) ou pluralização quebrada entre idiomas.
  - Concatenação de frases traduzidas que quebra gramática em outros idiomas.
- **Contratos Públicos:**
  - Alteração incompatível (*breaking change*) em payload de API, tipos exportados, eventos ou formatos de arquivo sem versionamento/aviso.
