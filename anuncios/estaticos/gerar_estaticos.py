"""Imagens 1080x1350 (4:5) dos anúncios estáticos do livro Deus na Tempestade.
Uso: python gerar_estaticos.py <pasta-do-repo-livro> <pasta-dos-frames> <saida>
Os frames são dos vídeos do Google Flow (mãos na cozinha e mãos em oração), tirados com:
ffmpeg -ss 7 -i Couple_holding_hands_in_kitchen.mp4 -frames:v 1 maos.png
ffmpeg -ss 7 -i Elderly_hands_praying_at_table.mp4 -frames:v 1 oracao.png
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

repo, frames, out = (Path(p) for p in sys.argv[1:4])
out.mkdir(parents=True, exist_ok=True)
F = "C:/Windows/Fonts/"
W, H = 1080, 1350
OURO = (226, 184, 102)
OURO_ESCURO = (154, 107, 16)
CREME = (246, 236, 216)


def fonte(nome, tam):
    return ImageFont.truetype(F + nome, tam)


def quebrar(d, texto, f, largura):
    linhas, atual = [], ""
    for p in texto.split():
        teste = (atual + " " + p).strip()
        if d.textlength(teste.replace("*", ""), font=f) <= largura:
            atual = teste
        else:
            linhas.append(atual)
            atual = p
    return linhas + [atual]


def centro(img, texto, y, f, cor):
    d = ImageDraw.Draw(img)
    d.text(((W - d.textlength(texto, font=f)) / 2, y), texto, font=f, fill=cor)


def legenda(img, linhas, y, tam=58):
    """Caixas brancas com texto preto (estilo do vídeo); palavras entre * em dourado."""
    d = ImageDraw.Draw(img)
    f = fonte("segoeuib.ttf", tam)
    alt = int(tam * 1.42)
    for linha in linhas:
        partes = [(p, i % 2 == 1) for i, p in enumerate(linha.split("*")) if p]
        largura = sum(d.textlength(p, font=f) for p, _ in partes)
        x = (W - largura) / 2
        d.rounded_rectangle([x - 26, y, x + largura + 26, y + alt - 6], radius=18, fill="white")
        for p, destaque in partes:
            d.text((x, y + alt * 0.1), p, font=f, fill=OURO_ESCURO if destaque else (17, 17, 17))
            x += d.textlength(p, font=f)
        y += alt


def recorte(nome, y0):
    """Frame 720x1280 do vídeo, recortado em 4:5 e ampliado para 1080x1350."""
    im = Image.open(frames / nome).convert("RGB")
    return im.crop((0, y0, 720, y0 + 900)).resize((W, H), Image.LANCZOS)


def escurecer(img, y_ini, y_fim, forca, para_baixo=True):
    """Degradê preto entre y_ini e y_fim (mais forte embaixo, ou em cima se para_baixo=False)."""
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    for y in range(y_ini, y_fim):
        t = (y - y_ini) / max(1, y_fim - y_ini)
        d.line([(0, y), (W, y)], fill=int(forca * (t if para_baixo else 1 - t)))
    if para_baixo:
        d.rectangle([0, y_fim, W, H], fill=forca)
    else:
        d.rectangle([0, 0, W, y_ini], fill=forca)
    img.paste((0, 0, 0), (0, 0), m)


def capa(caminho, altura):
    c = Image.open(caminho).convert("RGB")
    return c.resize((int(c.width * altura / c.height), altura), Image.LANCZOS)


def sombra(img, caixa, raio=30, forca=190):
    s = Image.new("L", img.size, 0)
    ImageDraw.Draw(s).rectangle(caixa, fill=forca)
    img.paste((0, 0, 0), (0, 0), s.filter(ImageFilter.GaussianBlur(raio)))


def faixa_do_livro(img, frase, y=1110):
    """Rodapé: capa pequena + título + frase + preço."""
    cp = capa(repo / "historia/img/capa.jpg", 200)
    x = 70
    sombra(img, (x, y, x + cp.width, y + cp.height), 20, 220)
    img.paste(cp, (x, y))
    d = ImageDraw.Draw(img)
    tx = x + cp.width + 36
    d.text((tx, y + 8), "Deus na Tempestade", font=fonte("georgiab.ttf", 50), fill="white")
    d.text((tx, y + 76), frase, font=fonte("georgiai.ttf", 31), fill=OURO)
    d.text((tx, y + 128), "Livro digital · R$ 29,99", font=fonte("segoeuib.ttf", 34), fill=CREME)


def fundo():
    """Gradiente escuro com brilho dourado, como o topo da página."""
    base = Image.new("RGB", (W, H), (7, 16, 27))
    brilho = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(brilho).ellipse([140, 260, 940, 1060], fill=(110, 80, 30))
    brilho = brilho.filter(ImageFilter.GaussianBlur(170))
    return Image.blend(base, Image.composite(brilho, base, brilho.convert("L")), 0.85)


# 1. A mão segurando a minha (para quem cuida de alguém)
a = recorte("maos.png", 330)
escurecer(a, 880, 1090, 235)
legenda(a, ["Ela não perguntou nada.", "Só segurou a *minha mão*."], 70)
faixa_do_livro(a, "Uma história real de fé e superação")
a.save(out / "1-mao.jpg", quality=92)

# 2. A promessa de Isaías 41:10 (as mãos em oração)
b = recorte("oracao.png", 380)
escurecer(b, 120, 640, 215, para_baixo=False)
escurecer(b, 900, 1090, 235)
d = ImageDraw.Draw(b)
f = fonte("georgiai.ttf", 64)
y = 90
for ln in quebrar(d, "“Não temas, porque eu sou contigo; não te assombres, porque eu sou o teu Deus.”", f, 900):
    centro(b, ln, y, f, "white")
    y += 86
centro(b, "ISAÍAS 41:10", y + 22, fonte("segoeuib.ttf", 36), OURO)
faixa_do_livro(b, "A promessa que eu lia de madrugada")
b.save(out / "2-promessa.jpg", quality=92)

# 3. Carta (fundo de papel, cara de bilhete)
c = Image.new("RGB", (W, H), (247, 240, 224))
borda = Image.new("L", (W, H), 0)
ImageDraw.Draw(borda).rectangle([0, 0, W, H], outline=255, width=90)
c.paste((205, 184, 150), (0, 0), borda.filter(ImageFilter.GaussianBlur(70)).point(lambda v: int(v * 0.55)))
d = ImageDraw.Draw(c)
TINTA = (52, 40, 30)
d.text((90, 92), "Para quem está atravessando", font=fonte("georgiai.ttf", 48), fill=OURO_ESCURO)
d.text((90, 152), "uma tempestade,", font=fonte("georgiai.ttf", 48), fill=OURO_ESCURO)
paragrafos = [
    "Quando o médico disse a palavra câncer, o chão sumiu. Tive medo de morrer, de dar trabalho, "
    "de deixar a minha esposa sozinha.",
    "Numa madrugada, sentado no escuro da cozinha, eu só consegui dizer: “Deus, eu estou com medo.”",
    "Foi ali que Ele começou a me responder: com uma xícara de café e uma mão segurando a minha.",
    "Escrevi a minha história num livro. Que ela seja um pouco de luz na sua noite.",
]
f = fonte("georgia.ttf", 44)
y = 270
for p in paragrafos:
    for ln in quebrar(d, p, f, 900):
        d.text((90, y), ln, font=f, fill=TINTA)
        y += 64
    y += 30
foto = Image.open(repo / "historia/img/autor.jpg").convert("RGB")
lado = min(foto.size)
foto = foto.crop(((foto.width - lado) // 2, 0, (foto.width + lado) // 2, lado)).resize((150, 150), Image.LANCZOS)
mascara = Image.new("L", (150, 150), 0)
ImageDraw.Draw(mascara).ellipse([0, 0, 149, 149], fill=255)
ys = y + 30
c.paste(foto, (90, ys), mascara)
d.text((270, ys + 22), "David Santos da Costa", font=fonte("georgiab.ttf", 40), fill=TINTA)
d.text((270, ys + 80), "75 anos · autor de Deus na Tempestade", font=fonte("segoeui.ttf", 31), fill=(110, 88, 60))
c.save(out / "3-carta.jpg", quality=92)
print("carta: texto termina em", y, "assinatura em", ys)

# 4. A igreja e o combo
e = fundo()
d = ImageDraw.Draw(e)
f = fonte("georgiai.ttf", 50)
y = 80
for ln in quebrar(d, "“A igreja me levou ao hospital, trouxe sopa e orou por mim quando eu não conseguia.”", f, 920):
    centro(e, ln, y, f, "white")
    y += 68
c1 = capa(repo / "historia/img/capa.jpg", 600)
c2 = capa(repo / "historia/img/capa-volume2.jpg", 600)
x1 = W // 2 - c1.width + 35
x2 = W // 2 - 35
yc = y + 50
sombra(e, (x1, yc + 20, x2 + c2.width, yc + 60 + c2.height))
e.paste(c1, (x1, yc))
e.paste(c2, (x2, yc + 50))
ys = yc + 50 + c2.height + 50
texto = "Combo 2 livros · R$ 45,90"
fs = fonte("segoeuib.ttf", 50)
wl = d.textlength(texto, font=fs)
d.rounded_rectangle([(W - wl) / 2 - 30, ys, (W + wl) / 2 + 30, ys + 72], radius=16, fill=OURO)
d.text(((W - wl) / 2, ys + 6), texto, font=fs, fill=(27, 19, 6))
centro(e, "Volume 2: Ninguém Atravessa Sozinho", ys + 100, fonte("segoeui.ttf", 38), CREME)
centro(e, "Para pastores, grupos de oração e famílias", ys + 156, fonte("georgiai.ttf", 34), OURO)
e.save(out / "4-igreja-combo.jpg", quality=92)
print("igreja: rodapé termina em", ys + 200)

print("ok", sorted(p.name for p in out.iterdir() if p.suffix == ".jpg"))
