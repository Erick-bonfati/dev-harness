---
name: find-offers
description: Use whenever the user asks to find, search, compare or monitor deals and product offers online (new or used). Runs the offer-hunting workflow with live browser collection, scam checks, persistent memory of seen or discarded listings, and structured reports.
---

# Busca de Ofertas

Motor e memória em `{{OFFERS_DIR}}/`:
`HARNESS.md` (contrato e relatório), `regras/confiabilidade.md`, `buscas/_template.md`, `inbox/links_manuais.md`, `memoria/historico.json`.

**Se a pasta não existir nesta máquina, avise o usuário** e peça para copiar o motor ou confirmar que quer uma busca avulsa sem memória. Não invente as regras.

1. **Pedido:** produto/specs, teto, região e condição. Faltando teto, região ou condição num pedido novo, faça 1 pergunta curta. Crie/atualize `buscas/<slug>.md`.
2. **Memória:** carregue o histórico (ignore `descartado`, detecte queda de preço) e o inbox.
3. **Coleta ao vivo** no navegador (ou busca web quando bastar), somente leitura. **Nunca** faça login, envie mensagem, compre ou contorne CAPTCHA/anti-bot; registre o site bloqueado e siga.
4. **Análise:** todo anúncio compatível dentro do teto entra em **Top Ofertas** com selo `Alta`/`Média`/`Alerta` justificado. Pegadinhas técnicas e near misses (até +10%) em **Descartados Relevantes**. 2–3 perguntas prontas para o vendedor em usados ou incompletos.
5. **Entrega:** salve `relatorios/<YYYY-MM-DD>_<slug>.md`, atualize o histórico e resuma os achados, alertas e fontes bloqueadas.
