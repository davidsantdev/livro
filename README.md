# Deus na Tempestade: página de vendas

Site estático (só HTML, CSS e imagens, sem nada para instalar) que fica em **https://aurina.com.br/historia/**.

```
historia/
  index.html            a página
  img/capa.jpg          capa do livro
  img/autor-com-o-livro.jpg
  img/autor.jpg         retrato redondo
  img/compartilhar.jpg  imagem que aparece ao compartilhar o link (WhatsApp/Facebook), 1200x630
```

## Como publicar no servidor

1. Copie a pasta `historia/` inteira para a raiz do site aurina.com.br, de modo que o arquivo fique em `<raiz do site>/historia/index.html`.
2. Abra https://aurina.com.br/historia/ e confira. O endereço precisa terminar com a barra `/`, ou o servidor precisa redirecionar `/historia` para `/historia/`.
3. O site precisa de HTTPS (cadeado), porque o Facebook exige isso nos anúncios.

## Antes de divulgar

- [ ] **Link de compra:** em `historia/index.html`, procure `LINK_DE_COMPRA` (no fim do arquivo) e cole o link do checkout da Cakto entre as aspas. Todos os botões "Comprar" passam a usar esse link.
- [ ] **Pixel da Meta:** cole o código do pixel onde está o comentário `Pixel da Meta`, no `<head>`.
- [ ] **Conferir o trecho:** a seção "Leia um trecho" usa a cena da cozinha do capítulo 3, que ainda está marcada para confirmação no rascunho do livro.
- [ ] Testar a pré-visualização do link em https://developers.facebook.com/tools/debug/

## Importante

O PDF do livro **não** fica neste repositório nem no site. Ele é o produto vendido, e quem faz a entrega depois do pagamento é a plataforma (Cakto/Kiwify).
