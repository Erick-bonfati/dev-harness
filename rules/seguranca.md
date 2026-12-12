# Regras de Segurança (Checklist Prático OWASP)

Aplicadas durante `desenvolvimento` e auditadas pelo Revisor de Segurança no `code-review` multi-agente.

---

## 1. Segredos e Dados Sensíveis
- **Zero segredos no código ou histórico Git:** senhas, API keys, JWT secrets, chaves privadas e `.env` nunca entram no repositório.
- Use variáveis de ambiente com validação no startup e forneça apenas `.env.example` com valores fictícios.
- Nunca registre senhas, tokens, CPF, cartões ou PII em logs, mensagens de erro ou URLs (query strings).

## 2. Validação e Injeção
- Trate **toda entrada externa** (body, query, headers, arquivos, webhooks, parâmetros de CLI) como não confiável; valide esquema, tipos e limites na fronteira.
- **SQL / NoSQL:** use exclusivamente queries parametrizadas / ORM seguro — nunca concatene strings em queries.
- **Shell / Comandos:** nunca passe entrada de usuário para `sh -c`, `eval`, `exec` ou interpolação de shell; use listas de argumentos (`spawn`/`subprocess` sem `shell=True`).
- **XSS / HTML:** sanitize ou escape qualquer conteúdo dinâmico antes de renderizar em HTML (`dangerouslySetInnerHTML`, `innerHTML`, templates).
- **Path Traversal:** ao ler/escrever arquivos com nome dinâmico, resolva o caminho canônico e confirme que permanece dentro do diretório permitido.

## 3. Autenticação, Autorização e Rede
- **Autorização no servidor (sempre):** nunca confie apenas em esconder botões no frontend; valide permissão e posse do recurso (*ownership*, prevenção de IDOR) no backend a cada ação.
- **Senhas e Tokens:** use algoritmos fortes (`bcrypt`, `argon2`, `scrypt`) para senhas e geradores criptográficos (`crypto.randomBytes` / `secrets`) para tokens/IDs sensíveis.
- **CORS e Headers:** evite `Access-Control-Allow-Origin: *` combinado com credenciais.
- **Rate Limiting e Timeouts:** toda chamada HTTP externa deve ter timeout explícito; rotas sensíveis (login, reset de senha) devem prever proteção contra força bruta.

## 4. Dependências
- Antes de adicionar dependência nova (`PERGUNTE ANTES`), prefira biblioteca padrão ou pacotes maduros/mantidos; nunca instale pacotes suspeitos ou desnecessários.
