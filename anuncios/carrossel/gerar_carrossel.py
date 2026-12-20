"""Cartões 1080x1080 do carrossel do livro Deus na Tempestade.
Uso: python carrossel.py <pasta-do-repo-livro> <pasta-dos-frames> <saida>
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

repo, frames, out = (Path(p) for p in sys.argv[1:4])
out.mkdir(parents=True, exist_ok=True)
F = "C:/Windows/Fonts/"
S = 1080
OURO = (226, 184, 102)
OURO_ESCURO = (154, 107, 16)


def fonte(nome, tam):
    return ImageFont.truetype(F + nome, tam)


def legenda(img, linhas, y_centro, tam=58):
    """Caixas brancas com texto preto (estilo do vídeo); palavras entre * em dourado."""
    d = ImageDraw.Draw(img)
    f = fonte("segoeuib.ttf", tam)
    alt = int(tam * 1.42)
    y = y_centro - alt * len(linhas) // 2
    for linha in linhas:
        partes = [(p, i % 2 == 1) for i, p in enumerate(linha.split("*")) if p]
        largura = sum(d.textlength(p, font=f) for p, _ in partes)
        x = (S - largura) / 2
        d.rounded_rectangle([x - 26, y, x + largura + 26, y + alt - 6], radius=18, fill="white")
        for p, destaque in partes:
            d.text((x, y + alt * 0.1), p, font=f, fill=OURO_ESCURO if destaque else (17, 17, 17))
            x += d.textlength(p, font=f)
        y += alt


def frame(nome, y0):
    im = Image.open(frames / nome).convert("RGB")
    return im.crop((0, y0, 1080, y0 + 1080))


def fundo():
    """Gradiente escuro com brilho dourado, como o topo da página."""
    base = Image.new("RGB", (S, S), (7, 16, 27))
    brilho = Image.new("RGB", (S, S), (0, 0, 0))
    d = ImageDraw.Draw(brilho)
    d.ellipse([140, 60, 940, 860], fill=(110, 80, 30))
    brilho = brilho.filter(ImageFilter.GaussianBlur(170))
    return Image.blend(base, Image.composite(brilho, base, brilho.convert("L")), 0.85)


def capa(caminho, altura):
    c = Image.open(caminho).convert("RGB")
    return c.resize((int(c.width * altura / c.height), altura), Image.LANCZOS)


def sombra(img, caixa, raio=40, forca=170):
    s = Image.new("L", img.size, 0)
    ImageDraw.Draw(s).rectangle(caixa, fill=forca)
    s = s.filter(ImageFilter.GaussianBlur(raio))
    img.paste((0, 0, 0), (0, 0), s)


def selo(img, texto, y, tam=50):
    d = ImageDraw.Draw(img)
    f = fonte("segoeuib.ttf", tam)
    w = d.textlength(texto, font=f)
    x = (S - w) / 2
    d.rounded_rectangle([x - 30, y, x + w + 30, y + tam * 1.45], radius=16, fill=OURO)
    d.text((x, y + tam * 0.12), texto, font=f, fill=(27, 19, 6))


def linha(img, texto, y, tam=40, cor=(246, 236, 216), nome="segoeui.ttf"):
    d = ImageDraw.Draw(img)
    f = fonte(nome, tam)
    d.text(((S - d.textlength(texto, font=f)) / 2, y), texto, font=f, fill=cor)


# 1 e 2: cenas do vídeo (as legendas já vêm nele)
frame("f1.0.png", 420).save(out / "1-tempestade.jpg", quality=92)
frame("f3.6.png", 420).save(out / "2-luz.jpg", quality=92)

# 3: o autor com o livro
a = Image.open(repo / "historia/img/autor-com-o-livro.jpg").convert("RGB").crop((0, 120, 900, 1020)).resize((S, S), Image.LANCZOS)
legenda(a, ["Aos *75 anos*, escrevi", "a minha história."], 905)
a.save(out / "3-autor.jpg", quality=92)

# 4: a capa e o preço
c4 = fundo()
cp = capa(repo / "historia/img/capa.jpg", 690)
x = (S - cp.width) // 2
sombra(c4, (x, 70, x + cp.width, 70 + cp.height))
c4.paste(cp, (x, 60))
selo(c4, "Livro digital · R$ 19,90", 800)
linha(c4, "Pix ou cartão · chega no seu e-mail na hora", 905)
linha(c4, "Uma história real de fé e superação", 965, 34, OURO, "georgiai.ttf")
c4.save(out / "4-livro.jpg", quality=92)

# 5: o combo
c5 = fundo()
c1 = capa(repo / "historia/img/capa.jpg", 600)
c2 = capa(repo / "historia/img/capa-volume2.jpg", 600)
x1 = S // 2 - c1.width + 70
x2 = S // 2 - 70
sombra(c5, (x1, 90, x2 + c2.width, 130 + c2.height))
c5.paste(c1, (x1, 70))
c5.paste(c2, (x2, 120))
selo(c5, "Combo 2 livros · R$ 29,90", 790)
linha(c5, "Com o volume 2: Ninguém Atravessa Sozinho", 895)
linha(c5, "Para dar de presente ao pastor ou ao grupo de oração", 955, 32, OURO, "georgiai.ttf")
c5.save(out / "5-combo.jpg", quality=92)

print("ok", sorted(p.name for p in out.iterdir()))
