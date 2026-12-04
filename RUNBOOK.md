# Rotina de atualização do dashboard AIAMI

Regras fixas (Seiji):
- NUNCA aprovar/aceitar solicitação de amostra. Só ler e atualizar.
- Só creators que entraram a partir do convite "Inauguração AIAMI" (03/11/2026).
- Responder em português do Brasil. Marcar como [Não verificado] o que não foi confirmado.

Arquivos: `tools/build.py` (gera `index.html` a partir de `tools/tpl.html`; rode da raiz do repo: `python3 tools/build.py`),
`tools/seed.json` (datas das últimas mensagens lidas do chat, creators que responderam, limite de 5 msgs),
`tools/vid.json` (vídeos por creator), `tools/test.js` (teste jsdom, opcional).

Passos:
1. Chrome (Claude in Chrome): abrir https://affiliate.tiktok.com/affiliate/sample/sample-request?shop_region=BR&shop_id=7494303711271487004
   Ler as abas Enviadas, Em andamento (2 páginas de 50), Concluídas, A analisar. Atualizar as strings `V`, `T`, `Ch`, `ORD` em `tools/build.py` (formato `creator:produto,produto`; índices de produto na lista PROD do build.py).
2. Seller Center > Pedidos a enviar (https://seller-br.tiktok.com/order?order_status[]=1&selected_sort=1&tab=to_ship&shop_region=BR): atualizar `S`.
3. Vídeos: nas linhas concluídas, "Ver conteúdo" mostra os vídeos; data = (content_id >> 32) em segundos unix. Atualizar `tools/vid.json`.
4. Chat: abrir https://affiliate.tiktok.com/seller/im?shop_region=BR&shop_id=7494303711271487004. A lista (`.arco-list-content.arco-list-virtual`) é virtualizada: rolar de 250 em 250 px lendo `.arco-list-item` (handle, data, prévia, "Sem resposta" = criador respondeu e ficamos sem responder). Atualizar `tools/seed.json`: SEED (handle -> datas ISO da nossa última mensagem), RESP (criador respondeu e aguarda), LIM (chegou ao limite de 5 mensagens/30 dias), CHAT (data/hora da leitura). Só vale para creators das listas C e T do dashboard.
5. Ajustar o carimbo de data/hora (`replace('__STAMP__', ...)` no build.py), rodar `python3 tools/build.py`, `git commit`, `git push origin HEAD:main`.
6. Republicar o artefato "AIAMI — Creators e amostras" (slug 35c45c84-f4c2-4612-81b6-3123792d9320) com `index.html` (get_artifact para pegar a versão atual, depois publish_files).

Limite do TikTok: até 5 mensagens por creator antes de ele responder; depois só 30 dias após a última.
