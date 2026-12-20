# Para o próximo Claude: como continuar este projeto

Atualizado em 19/12/2026. Leia tudo antes de mexer em qualquer coisa.

## 1. Quem é o cliente e como falar com ele

- **David Santos da Costa**, 75 anos, venceu um câncer no intestino. Fala por **chamada de voz** em português; a transcrição às vezes troca palavras ("Cacto" = Cakto, "Cláudio" = Claude).
- Pediu para **economizar**: respostas curtas, sem narrar cada passo. Frases simples, sem jargão.
- Disse "pode fazer tudo de uma vez" e "tá tudo certo". Já **confirmou** todo o texto dos dois livros, os nomes e a cidade.
- A história aconteceu em **Tucuruí, interior do Pará**. Depois ele voltou para a cidade natal dele, no interior.
- Pessoas da igreja (nomes confirmados por ele): José, Anderson, Washington, Pastor "Trovão" (apelido, pela voz forte), Aguilar, Maria, Júlia, Antônia, Fátima.
- **Não há depoimentos** de outras pessoas. Nunca invente depoimento de gente real; no volume 2 há cartas de gratidão escritas pelo próprio David.
- A fé aparece **junto** com o tratamento médico. Nada de promessa de cura (ética e regras do Facebook).

## 2. O que já está pronto

Pasta principal neste computador: `C:\Users\Usuario\Documents\velho\`

| O quê | Onde |
|---|---|
| Livro 1, "Deus na Tempestade" (PDF final, 39 p.) | `01-livro/Deus-na-Tempestade.pdf` |
| Livro 2, "Ninguém Atravessa Sozinho" (PDF final, 24 p.) | `01-livro/Ninguem-Atravessa-Sozinho.pdf` |
| Rascunhos com as partes inventadas em amarelo | `01-livro/*-rascunho.pdf` |
| Capas (Jesus com a mão ferida, barco, retrato redondo do David) | `02-capa/capa-frente.*`, `02-capa/capa-volume2.*` |
| Foto do David segurando o livro novo | `03-foto/foto-com-o-livro.jpg` |
| 4 anúncios prontos + textos e cuidados com o Facebook | `04-anuncios/` |
| Vídeo do anúncio para Reels e Stories (vertical, 15 s, legendas e louvor) | `05-video/anuncio-reels-1080x1920.mp4` |
| Imagens e textos para cadastro na Cakto | `06-cakto/` (`cadastro-produtos.md` tem tudo) |
| Fontes (HTML dos livros, scripts Python das capas e da foto) | `fontes/` |
| Site de vendas (repositório git) | `site-aurina/` |

**Site:** `site-aurina/historia/` (página de vendas) e `site-aurina/historia/obrigado/` (página de obrigado com oferta do volume 2). Endereço final: https://aurina.com.br/historia/
- Repositório: https://github.com/davidsantdev/livro.git, branch `main`. Tudo enviado até o commit `24d0511`.
- O David publica no domínio a partir do **outro computador** dele. Instruções em `site-aurina/README.md`; o funil está explicado em `site-aurina/FUNIL.md`.
- **Os PDFs nunca vão para o GitHub nem para o site** (`.gitignore` bloqueia `*.pdf`). Quem entrega o PDF é a Cakto.

**Preços (funil), desde 20/12/2026** (antes: 29,99 / 45,90 / 15,91; baixados porque 12 visitas do anúncio não tocaram em comprar):
- Livro 1: **R$ 19,90**
- Combo com os dois livros: **R$ 29,90**
- Volume 2 sozinho (order bump no checkout do livro 1 e oferta na página de obrigado): **R$ 10,00** (19,90 + 10,00 = 29,90)
- A Cakto soma R$ 0,99 de "taxa de serviço" no checkout.

**Página refeita em 20/12/2026** (o dono pediu "mais confiável, mais profissional"): faixa de confiança no topo,
capa em 3D, preço de lançamento e botão verde já na primeira tela do celular (vai direto ao checkout do livro),
"Como você recebe o livro" em 3 passos, celular mostrando o PDF, selo de garantia de 7 dias, perguntas "É seguro
comprar?" e "E se eu não gostar?", barra fixa com a capa e o preço. Fontes Playfair Display e Lora (Google Fonts).
Sem depoimentos (não há compradores ainda; nunca inventar).
**Clarity só do livro** (20/12/2026): projeto "Livro Deus na Tempestade", ID `zw2kjpnl5i`, nas duas páginas; o toque em
comprar vira o evento `clicou_comprar` (filtro em Gravações → Eventos personalizados).
**Vídeo do autor falando** (20/12/2026, `anuncios/anuncio-autor-falando-1080x1920.mp4`, montado por
`anuncios/montar_fala_autor.py`): dois clipes do Google Flow (Veo 3.1 Lite, 10 créditos cada, modo Frames com a foto
com o livro como quadro inicial e a fala em português entre aspas no comando). O David ouviu e aprovou a voz ("é
literalmente a minha voz"). Os clipes do Flow fazem uma fusão feia no último meio segundo: cortar em ~7,4 s.

## 3. Cakto: onde parou

A conta da Cakto já está aberta no Chrome do David (extensão Claude in Chrome).

**Produto 1: Deus na Tempestade (PRONTO)**
- ID `d584f536-be35-4d3b-a678-372059ea64d4`, ativo, R$ 29,99, até 7x, 7 formas de pagamento.
- Link do checkout: **https://pay.cakto.com.br/5bmioys_1504123**
- Área de membros (Cakto Members): seção "Seu livro" com o ebook "Deus na Tempestade" (PDF enviado, download permitido, liberação imediata), título e mensagem de boas-vindas.
- Página de vendas cadastrada: https://aurina.com.br/historia/

- Order bump no checkout: oferece o Produto 3 por R$ 15,91, com a imagem da capa (feito em 19/12/2026).
- Página de obrigado (Ofertas → Upsell e Downsell): `https://aurina.com.br/historia/obrigado/`.

**Produto 3: Ninguém Atravessa Sozinho (volume 2) (PRONTO)**
- ID `86a09ebc-9132-4abe-b7b1-303983fefa2e`, ativo, R$ 15,91, vitalício, entrega por Cakto Members.
- Link do checkout: **https://pay.cakto.com.br/7jspuqj_1504153**
- Área de membros: seção "Seu livro" com o ebook (PDF de 24 páginas, download permitido, liberação imediata).
- Página de obrigado: `https://aurina.com.br/historia/obrigado/?combo=1`.

**Produto 2: Combo (PRONTO)**
- ID `92ac8b50-2b82-4bc9-a26a-15649a6e950d`, ativo, R$ 45,90, até 11x, entrega por Cakto Members.
- Link do checkout: **https://pay.cakto.com.br/prcpbrk_1504585**
- Área de membros: título "Seus dois livros", seção "Seus livros" com os dois ebooks (PDFs, download permitido, liberação imediata).
- Página de obrigado: `https://aurina.com.br/historia/obrigado/?combo=1`.

**Rascunho sobrando:** existe um "Combo..." com status **Aguardando configuração** (R$ 29,99), criado numa sessão anterior. Não está à venda. Só apague se o David autorizar.

## 4. O que falta fazer, em ordem

Itens 1 a 5 da lista antiga **feitos em 19/12/2026**: volume 2 completo, combo criado, order bump, páginas de obrigado e os três links no site (commit `241d6cb`, já no GitHub).

6. **Publicar o site: integrado em 19/12/2026 no repositório da loja** (`davidsantdev/loja-joia`, o Next.js do aurina.com.br). A
   pasta `historia/` daqui é copiada para `public/historia/` de lá por `node scripts/atualizar-historia.mjs` (troca os
   caminhos relativos por `/historia/img/...` e põe `noindex`: o David não quer que cliente da loja de joias ache o livro
   no Google). **Mudou algo em `historia/`? Faça o push aqui e avise:** a cópia da loja só muda quando o script roda lá e o
   David publica a loja.
   - **Pixel da Meta só do livro:** "Livro Deus na Tempestade" (`1490005103298858`), na mesma conta de anúncios da Aurina.
     PageView + ViewContent na página de vendas, InitiateCheckout nos botões de compra, Purchase na página de obrigado
     (29,99; 45,90 com `?combo=1`). A Cakto não está logada no outro computador; se ligar o pixel lá, tire o Purchase do
     obrigado.
7. **Anúncio em vídeo: FEITO em 19/12/2026.** Arquivo final: `05-video/anuncio-reels-1080x1920.mp4` (1080x1920, 30 qps, 15 s, H.264 + AAC, volume -16 LUFS). Uma cópia está no GitHub em `site-aurina/anuncios/` (fora da pasta `historia/`, então não vai para o site).
   - Cenas: barco na tempestade que se acalma com a luz (Flow) → David sorrindo com o livro (Flow) → capa com "Livro digital · R$ 29,99" e "Toque em Saiba mais".
   - Legendas no estilo do Instagram (caixa branca, letra preta; "Deus" e "75 anos" em dourado). Textos tirados de `04-anuncios/textos-dos-anuncios.md`.
   - Música: louvor instrumental **original**, gerado por `fontes/gerar_louvor.py` (piano e fundo suave em Ré maior). Sem direito autoral de terceiros.
   - Para refazer: `python fontes/montar_anuncio.py <pasta-temporária>` (precisa de ffmpeg, numpy, scipy e Pillow; textos e tempos das legendas ficam no topo do script).
   - Clipes do Flow em `05-video/tempestade.mp4` e `05-video/david-livro.mp4`. Projeto no Flow: https://flow.google.com/project/5e9ae942-1773-4b6b-a272-a021d6981a9c (gastou 24 créditos grátis; baixar em 720p é grátis, 1080p pede plano).
   - O Flow Music deu erro e pede conta nova; não foi usado.
8. **Facebook/Meta**: pixel feito (item 6). Os anúncios estão sendo montados a partir do outro computador (repositório da
   loja, `docs/estado-atual.md`), com o vídeo acima e um carrossel. Para Reels e Stories use o vídeo com o Texto 1 e o botão "Saiba mais".
   - **19/12/2026, no ar:** campanha "Livro Deus na Tempestade - Vendas - dez-19 - R$ 20 dia", um conjunto só (Brasil,
     35+, posicionamentos automáticos, compra no pixel do livro) com 7 anúncios de ângulos diferentes, para a Meta
     escolher: vídeo reels 15 s, vídeo da cozinha 18 s, carrossel de 5 cartões e 4 imagens 1080x1350 em
     `anuncios/estaticos/` (a mão: para quem cuida de alguém; a promessa: Isaías 41:10; a carta: texto em papel,
     com cara de bilhete; a igreja com o combo, que leva a `#oferta`). Refazer as imagens:
     `python anuncios/estaticos/gerar_estaticos.py <repo-livro> <pasta-dos-frames> <saída>` (frames do Flow, ver o topo do script).

## 5. O que só o David pode fazer

- Entrar em contas (login, senhas, códigos de verificação).
- Aceitar termos da Cakto, cadastrar CPF e conta bancária para receber.
- Pagar qualquer coisa (anúncios, plano do Google Flow).
- Nunca digite senha, CPF ou dados de banco por ele.

## 6. Dicas técnicas

- **Chrome nesta extensão do VS Code:** o Claude in Chrome não liga sozinho em toda conversa. O David liga digitando `/`, escolhendo **Claude in Chrome** e ativando (vale para as próximas conversas), ou escrevendo `@browser` na mensagem (vale só para aquela conversa).
- **Voz:** ligada em 19/12/2026 em `~/.claude/settings.json` (`voiceEnabled`, `voice.enabled`, modo `tap`, `language: portuguese`). O botão do microfone fica na caixa de mensagem; se não aparecer, recarregar a janela do VS Code (Ctrl+Shift+P → "Reload Window"). A "chamada de voz" oficial (Claude fala e ouve) **não está liberada** para esta conta no VS Code (flag da Anthropic desligada). No lugar dela, neste computador, um hook `Stop` lê cada resposta em voz alta com a voz Maria do Windows (`~/.claude/hooks/falar.ps1`), e um hook `UserPromptSubmit` corta a fala quando o David manda mensagem nova (`calar.ps1`). Para desligar a fala: criar o arquivo vazio `~/.claude/hooks/sem-voz`. Por isso, escreva respostas que soem bem lidas em voz alta: frases curtas, sem tabelas nem links longos.

- **Cakto:** a descrição do produto precisa de no mínimo 100 caracteres. Ao enviar imagem abre uma janela "Editar Imagem"; é preciso clicar em **Salvar** nela e depois no Salvar do painel. Para enviar arquivo use a ferramenta de upload no `file-input` escondido, sem clicar no botão (clicar abre a janela do Windows).
- **Python:** o venv que usei ficava na pasta temporária da sessão e pode ter sido apagado. Para recriar: `python -m venv venv` e `pip install pillow numpy opencv-python-headless pypdfium2`.
- **Capa:** `fontes/gerar_capa.py` gera a capa (variáveis de ambiente para o volume 2, veja o topo do script); `fontes/render.sh` tira o PNG com o Edge.
- **PDF:** `fontes/gerar_finais.py` gera `livro-final.html` e `livro2-final.html` (sem marcas amarelas); o PDF sai do Edge com `--print-to-pdf --no-pdf-header-footer`.
- **Foto com o livro:** `fontes/montar_foto.py` (encaixe em perspectiva e máscara das mãos).
- **Git:** usuário "David Santos" já configurado. Às vezes o push pede para repetir o comando; é só repetir.
