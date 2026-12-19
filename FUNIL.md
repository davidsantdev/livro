# Funil de vendas: Deus na Tempestade

## O caminho do cliente

```
Anúncio no Facebook/Instagram
        │
        ▼
aurina.com.br/historia/  (página de vendas)
        │
        ├── "Quero só o livro"  → checkout Cakto: Deus na Tempestade, R$ 29,99
        │                             └── order bump: + Ninguém Atravessa Sozinho por R$ 15,91
        │
        └── "Quero o combo" (recomendado) → checkout Cakto: Combo, R$ 45,90
        │
        ▼
aurina.com.br/historia/obrigado/
        ├── comprou só o livro → vê a oferta do volume 2 por R$ 15,91
        └── comprou o combo   → (?combo=1) não vê a oferta
        │
        ▼
E-mail da Cakto com o PDF
```

R$ 29,99 + R$ 15,91 = R$ 45,90. Quem compra só o livro e depois completa paga o mesmo que o combo, nem mais nem menos.

## 1. Produtos a cadastrar na Cakto

| Produto | Preço | Arquivo entregue |
|---|---|---|
| Deus na Tempestade | R$ 29,99 | PDF do volume 1 |
| Combo: Deus na Tempestade + Ninguém Atravessa Sozinho | R$ 45,90 | os dois PDFs |
| Ninguém Atravessa Sozinho (complemento) | R$ 15,91 | PDF do volume 2 |

- No checkout do **livro sozinho**, ative o **order bump** com o produto "Ninguém Atravessa Sozinho (complemento)". A Cakto tem essa função; ela aparece na documentação da API em `order-bumps`. Sugestão de texto: *"Sim! Quero também o volume 2, sobre a importância da igreja na tempestade, por apenas + R$ 15,91."*
- **Página depois da compra.** Se a Cakto permitir redirecionar o cliente depois do pagamento (confira nas configurações do produto), use:
  - livro sozinho → `https://aurina.com.br/historia/obrigado/`
  - combo e complemento → `https://aurina.com.br/historia/obrigado/?combo=1`

  Se não permitir, tudo bem: o e-mail da Cakto entrega o PDF do mesmo jeito.
- Os PDFs ficam na pasta `01-livro` do computador onde os livros foram feitos. Eles **não** vão para o GitHub nem para o site.

## 2. Colar os links de compra no site

- `historia/index.html`, no fim do arquivo: `LINK_LIVRO` e `LINK_COMBO`.
- `historia/obrigado/index.html`, no fim do arquivo: `LINK_VOLUME2` (o checkout do complemento).

## 3. Pixel da Meta

- Cole o código do pixel no `<head>` das duas páginas (há um comentário marcando o lugar).
- Se a Cakto tiver integração com o Pixel da Meta, ative por lá o evento de compra (Purchase). Assim o Facebook aprende quem compra.

## 4. Anúncios

Imagens em `04-anuncios` (no computador dos livros): feed, quadrado, stories e **combo**. Os textos e os cuidados com as regras do Facebook estão em `textos-dos-anuncios.md`.

- **Campanha:** objetivo Vendas, com o link https://aurina.com.br/historia/
- **Conjunto 1 (público novo):** Brasil, a partir de 35 anos, interesses em Bíblia, cristianismo, igreja e música gospel. Coloque as 4 imagens juntas e deixe o Facebook escolher a melhor.
- **Conjunto 2 (remarketing), quando o pixel tiver visitas:** quem visitou a página nos últimos 7 dias e não comprou, com a imagem do combo e o texto do versículo.
- Orçamento de teste: R$ 20 a R$ 30 por dia durante 7 dias. Depois, deixe rodando só o que vender.

## 5. Antes de começar a vender

- [ ] O autor leu e confirmou as partes em amarelo dos dois livros, e o amarelo foi retirado.
- [ ] **A parte 4 do volume 2 ("Vozes da igreja") foi preenchida com relatos reais** do pastor Trovão e dos irmãos, gravados em áudio e transcritos. A página de vendas promete esses relatos.
- [ ] Os PDFs finais foram gerados sem a página "Como revisar este rascunho".
- [ ] Os três links de checkout foram colados no site e testados com uma compra.
- [ ] A página está no ar com HTTPS em https://aurina.com.br/historia/
