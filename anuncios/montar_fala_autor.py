"""Vídeo 3 do livro: o autor falando (clipes do Google Flow / Veo 3.1 a partir da foto dele com o livro), 1080x1920.
Uso: python montar_fala_autor.py <clipe1.mp4> <clipe2.mp4> <video-reels-novo-preco.mp4> <saida.mp4> <pasta-temp> [--sem-voz]
Clipe 1: "Quando o médico disse câncer, o chão sumiu. Mas foi nessa tempestade que eu encontrei Deus."
Clipe 2: "Eu contei tudo neste livro, para quem está atravessando um mar bravo. O link está aqui embaixo."
Corte seco entre os clipes (mesmo enquadramento); no fim, 4 s da capa com "Livro digital · R$ 19,90" do vídeo 1.
A voz é a gerada pelo Flow. Com --sem-voz sai só a música de fundo (versão para o autor dublar).
Os clipes do Flow fazem uma fusão estranha no último meio segundo: por isso o corte em CLIPE1/CLIPE2.
"""
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

args = [a for a in sys.argv[1:] if not a.startswith("--")]
sem_voz = "--sem-voz" in sys.argv
clipe1, clipe2, reels, saida, tmp = args[:5]
tmp = Path(tmp)
tmp.mkdir(parents=True, exist_ok=True)
W, H = 1080, 1920
CLIPE1, CLIPE2 = 7.55, 7.35  # duração útil de cada clipe
FIM_INI, FIM_DUR, FUSAO = 9.0, 4.0, 0.5  # capa do vídeo 1, dos 9 aos 13 s
T2 = CLIPE1                   # início do clipe 2
T3 = CLIPE1 + CLIPE2 - FUSAO  # início da capa
TOTAL = T3 + FIM_DUR

LEGENDAS = [
    (0.10, 3.50, ["Quando o médico disse *câncer*,", "o chão sumiu."]),
    (3.55, CLIPE1, ["Mas foi nessa tempestade", "que eu *encontrei Deus*."]),
    (T2 + 0.00, T2 + 2.25, ["Eu contei tudo", "*neste livro*,"]),
    (T2 + 2.30, T2 + 5.20, ["para quem está atravessando", "um mar bravo."]),
    (T2 + 5.25, T3, ["O link está", "*aqui embaixo*."]),
]
OURO = (154, 107, 16)


def png_legenda(linhas, caminho, tam=60, centro=0.435):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", tam)
    alt = int(tam * 1.42)
    y = int(H * centro) - alt * len(linhas) // 2
    for linha in linhas:
        partes = [(p, i % 2 == 1) for i, p in enumerate(linha.split("*")) if p]
        largura = sum(d.textlength(p, font=f) for p, _ in partes)
        x = (W - largura) / 2
        d.rounded_rectangle([x - 26, y, x + largura + 26, y + alt - 6], radius=18, fill="white")
        for p, destaque in partes:
            d.text((x, y + alt * 0.1), p, font=f, fill=OURO if destaque else (17, 17, 17))
            x += d.textlength(p, font=f)
        y += alt
    img.save(caminho)


pngs = []
for i, (_, _, linhas) in enumerate(LEGENDAS):
    p = tmp / f"fala{i}.png"
    png_legenda(linhas, p)
    pngs.append(p)

entradas = ["-i", clipe1, "-i", clipe2, "-i", reels]
for p in pngs:
    entradas += ["-loop", "1", "-t", f"{TOTAL:.3f}", "-i", str(p)]

esc = f"scale={W}:{H}:flags=lanczos,fps=30,setsar=1,format=yuv420p,settb=AVTB"
filtro = [
    f"[0:v]trim=0:{CLIPE1},setpts=PTS-STARTPTS,{esc}[va]",
    f"[1:v]trim=0:{CLIPE2},setpts=PTS-STARTPTS,{esc}[vb]",
    f"[2:v]trim={FIM_INI}:{FIM_INI + FIM_DUR},setpts=PTS-STARTPTS,{esc}[vc]",
    "[va][vb]concat=n=2:v=1:a=0,fps=30,settb=AVTB[vab]",
    f"[vab][vc]xfade=transition=fade:duration={FUSAO}:offset={T3:.3f}[vbase]",
]
atual = "vbase"
for i, (ini, fim, _) in enumerate(LEGENDAS):
    filtro.append(f"[{atual}][{3 + i}:v]overlay=0:0:enable='between(t,{ini:.3f},{fim:.3f})'[v{i}]")
    atual = f"v{i}"

# Música do vídeo 1 (0–15 s + o começo de novo, com fusão): baixinha sob a voz, sobe na capa.
sobe = T3
filtro += [
    "[2:a]atrim=0:15,asetpts=PTS-STARTPTS[m1]",
    "[2:a]atrim=0:8,asetpts=PTS-STARTPTS[m2]",
    "[m1][m2]acrossfade=d=2[mus]",
    f"[mus]atrim=0:{TOTAL:.3f},volume='if(lt(t,{sobe:.3f}),0.14,min(0.9,0.14+(t-{sobe:.3f})*1.5))':eval=frame,"
    f"afade=t=out:st={TOTAL - 1.2:.3f}:d=1.2[musf]",
]
if sem_voz:
    filtro.append("[musf]loudnorm=I=-16:TP=-1.5:LRA=11[aout]")
else:
    filtro += [
        f"[0:a]atrim=0:{CLIPE1},asetpts=PTS-STARTPTS,afade=t=out:st={CLIPE1 - 0.06:.3f}:d=0.06[aa]",
        f"[1:a]atrim=0:{CLIPE2},asetpts=PTS-STARTPTS,afade=t=out:st={CLIPE2 - 0.3:.3f}:d=0.3[ab]",
        "[aa][ab]concat=n=2:v=0:a=1[voz]",
        "[musf][voz]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[aout]",
    ]

cmd = ["ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", ";".join(filtro),
       "-map", f"[{atual}]", "-map", "[aout]", "-t", f"{TOTAL:.3f}",
       "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-profile:v", "high", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", saida]
subprocess.run(cmd, check=True)
print("ok", saida, f"{TOTAL:.2f}s")
