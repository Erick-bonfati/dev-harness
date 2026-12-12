---
name: find-offers
description: >-
  Use this skill whenever the user asks to find, search, compare, or monitor
  deals and product offers online (new or used, any product such as laptops,
  steering wheels, mugs, monitors, etc.). Runs the offer-hunting workflow with
  live browser collection, reliability/scam checks, persistent memory of seen
  or discarded listings, and structured reports.
---

# Skill: `find-offers` (Busca Automatizada de Ofertas)

Executa a busca real de ofertas para **qualquer produto** usando a estrutura persistente em `/home/erick/.gemini/antigravity/scratch/harness-ofertas/`.

---

## 1. Arquivos Base (Motor e Memória)
- Contrato e formato de relatório: `/home/erick/.gemini/antigravity/scratch/harness-ofertas/HARNESS.md`
- Regras universais de confiabilidade e bandeiras vermelhas: `/home/erick/.gemini/antigravity/scratch/harness-ofertas/regras/confiabilidade.md`
- Template de ficha: `/home/erick/.gemini/antigravity/scratch/harness-ofertas/buscas/_template.md`
- Inbox manual (anúncios de locais fechados como Facebook Marketplace/WhatsApp): `/home/erick/.gemini/antigravity/scratch/harness-ofertas/inbox/links_manuais.md`
- Memória persistente: `/home/erick/.gemini/antigravity/scratch/harness-ofertas/memoria/historico.json`

---

## 2. Fluxo Obrigatório

1. **Entender o Pedido e Checar Critérios Faltantes:**
   - Extraia: **produto/specs**, **teto de preço**, **região** (ou Brasil todo) e **condição** (novo, usado ou tanto faz).
   - Se o usuário já informou tudo (ou pediu para re-rodar uma ficha existente em `buscas/<slug>.md`), siga direto.
   - Se faltar **teto de preço**, **região** ou **condição** em um pedido novo, faça **1 pergunta curta e objetiva** no chat antes de sair navegando (ou assuma "Brasil todo / novo ou usado" se o usuário disser que tanto faz).
   - Crie ou atualize a ficha em `buscas/<slug>.md` (a partir de `_template.md`).

2. **Ler Memória e Inbox Manual:**
   - Carregue `memoria/historico.json` (para ignorar itens já marcados como `descartado` e detectar quedas de preço em itens anteriores) e `inbox/links_manuais.md`.

3. **Coleta Real ao Vivo (Navegador):**
   - Delegue a coleta ao subagente `browser` (`Model: "flash"`, somente leitura) nas fontes abertas relevantes (ex.: OLX na região do usuário, KaBuM!, Pelando, varejistas abertos e Mercado Livre se acessível sem login).
   - **Guardrail rígido:** nunca fazer login, nunca enviar mensagem a vendedor, nunca comprar e **nunca** tentar burlar CAPTCHA/anti-bot. Se qualquer site exigir login ou mostrar CAPTCHA (ex.: Facebook Marketplace, Shopee, Mercado Livre), registre o bloqueio de forma transparente e continue nas demais fontes.

4. **Análise, Confiabilidade e Transparência:**
   - Aplique `regras/confiabilidade.md`.
   - **Todos** os anúncios compatíveis dentro do teto de preço entram em **Top Ofertas**, **sempre com selo e aviso explícito** de confiabilidade (`Alta`, `Média` ou `Alerta` com justificativa objetiva). Nunca esconda um item dentro do teto sem explicação.
   - Destaque pegadinhas técnicas (ex.: geração antiga, acessório avulso sem base/kit, defeitos declarados) e **Near Misses** (pouco acima do teto, até +10%, que valem negociação) em **Descartados Relevantes**.
   - Inclua de **2 a 3 perguntas objetivas** prontas para o usuário enviar ao vendedor em anúncios usados ou incompletos.

5. **Persistência e Entrega:**
   - Salve o relatório em `/home/erick/.gemini/antigravity/scratch/harness-ofertas/relatorios/<YYYY-MM-DD>_<slug>.md` seguindo o formato de `HARNESS.md`.
   - Atualize `/home/erick/.gemini/antigravity/scratch/harness-ofertas/memoria/historico.json`.
   - Entregue um resumo conciso no chat com os melhores achados, alertas importantes, fontes bloqueadas (se houver) e o link clicável para o relatório completo.
