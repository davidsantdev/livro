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
| Imagens e textos para cadastro na Cakto | `06-cakto/` (`cadastro-produtos.md` tem tudo) |
| Fontes (HTML dos livros, scripts Python das capas e da foto) | `fontes/` |
| Site de vendas (repositório git) | `site-aurina/` |

**Site:** `site-aurina/historia/` (página de vendas) e `site-aurina/historia/obrigado/` (página de obrigado com oferta do volume 2). Endereço final: https://aurina.com.br/historia/
- Repositório: https://github.com/davidsantdev/livro.git, branch `main`. Tudo enviado até o commit `24d0511`.
- O David publica no domínio a partir do **outro computador** dele. Instruções em `site-aurina/README.md`; o funil está explicado em `site-aurina/FUNIL.md`.
- **Os PDFs nunca vão para o GitHub nem para o site** (`.gitignore` bloqueia `*.pdf`). Quem entrega o PDF é a Cakto.

**Preços (funil):**
- Livro 1: **R$ 29,99**
- Combo com os dois livros: **R$ 45,90**
- Volume 2 sozinho (order bump no checkout do livro 1 e oferta na página de obrigado): **R$ 15,91** (29,99 + 15,91 = 45,90)

## 3. Cakto: onde parou

A conta da Cakto já está aberta no Chrome do David (extensão Claude in Chrome).

**Produto 1: Deus na Tempestade (PRONTO)**
- ID `d584f536-be35-4d3b-a678-372059ea64d4`, ativo, R$ 29,99, até 7x, 7 formas de pagamento.
- Link do checkout: **https://pay.cakto.com.br/5bmioys_1504123**
- Área de membros (Cakto Members): seção "Seu livro" com o ebook "Deus na Tempestade" (PDF enviado, download permitido, liberação imediata), título e mensagem de boas-vindas.
- Página de vendas cadastrada: https://aurina.com.br/historia/

**Produto 3: Ninguém Atravessa Sozinho (volume 2) (EM ANDAMENTO)**
- Já preenchido: nome, descrição, imagem, preço R$ 15,91, vitalício. Parou na passagem da etapa 2 (Modelo de Pagamento) para a 3 (Configurações). A Cakto salva o progresso sozinha.
- Abra em Produtos e confira se ele já existe antes de criar outro, para não duplicar.

## 4. O que falta fazer, em ordem

1. **Terminar o Produto 3** (volume 2): etapa 3, entrega por Cakto Members; na área de membros, "Adicionar nova seção" → Conteúdo → Ebook → enviar `01-livro/Ninguem-Atravessa-Sozinho.pdf`, capa `02-capa/capa-volume2.jpg`, permitir download.
2. **Criar o Produto 2, o Combo** (R$ 45,90): nome, descrição e imagem em `06-cakto/cadastro-produtos.md`; imagem `06-cakto/produto-combo.jpg`. Na área de membros, colocar **os dois PDFs** (dois ebooks).
3. **Order bump** no checkout do Produto 1, oferecendo o Produto 3 por R$ 15,91. O texto está em `cadastro-produtos.md`.
4. **Página de obrigado** (se a Cakto tiver redirecionamento após a compra):
   - Produto 1 → `https://aurina.com.br/historia/obrigado/`
   - Combo e Produto 3 → `https://aurina.com.br/historia/obrigado/?combo=1`
5. **Colocar os links no site**, depois commit e push:
   - `site-aurina/historia/index.html`: `LINK_LIVRO` **já está colocado e enviado** (commit `7fa6c4e`). Falta `const LINK_COMBO = "<link do combo>";`
   - `site-aurina/historia/obrigado/index.html`: `const LINK_VOLUME2 = "<link do produto 3>";`
6. **Publicar o site** no aurina.com.br (pelo outro computador, conforme o README) e testar a compra no celular.
7. **Anúncio novo com o Google Flow** (pedido mais recente do David): usar as fotos dele (`fontes/foto-original.jpg`, `03-foto/foto-com-o-livro.jpg`, capas) para gerar um anúncio forte, talvez um vídeo curto. O Flow fica em labs.google/flow e precisa que **ele mesmo** entre na conta Google; pode exigir plano pago, então pergunte antes de assinar qualquer coisa. Use os textos de `04-anuncios/textos-dos-anuncios.md`. Não use imagem de antes e depois nem frase de cura.
8. **Facebook/Meta**: pixel na página (opcional) e subir os anúncios. Quem cria e paga a campanha é o David.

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
