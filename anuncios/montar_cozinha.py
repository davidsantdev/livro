"""Vídeo 2 do livro: "A cozinha às 3 da manhã" (cena do capítulo 3), vertical 1080x1920.
Uso: python montar_cozinha.py <clipe-noite.mp4> <clipe-amanhecer.mp4> <video-original.mp4> <saida.mp4> <pasta-temp>
Legendas no estilo do vídeo 1 (caixa branca, letra preta, destaque dourado entre *asteriscos*).
Fim: os últimos 4 s do vídeo 1 (capa, "Livro digital · R$ 29,99", "Toque em Saiba mais").
Som: a música original do vídeo 1 (estendida com fusão), por cima do som ambiente dos clipes, baixo.
"""
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

noite, amanhecer, original, saida, tmp = sys.argv[1:6]
tmp = Path(tmp)
tmp.mkdir(parents=True, exist_ok=True)
W, H = 1080, 1920
A_DUR, B_DUR, FIM = 8.0, 7.5, 4.0  # o fim vem dos segundos 11 a 15 do vídeo 1
TOTAL = A_DUR + B_DUR + FIM - 1.0  # duas fusões de 0,5 s

LEGENDAS = [
    (0.3, 3.9, ["Às 3 da manhã, na cozinha,", "eu disse: *Deus, estou com medo.*"]),
    (4.0, 7.6, ["Ela não perguntou nada.", "Só segurou a minha mão."]),
    (7.9, 11.2, ["Ao amanhecer, passou um café", "e disse baixinho:"]),
    (11.3, 14.4, ["“Seja o que for, a gente", "*atravessa junto*.”"]),
]
OURO = (154, 107, 16)


def png_legenda(linhas, caminho, tam=60):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", tam)
    alt = int(tam * 1.42)
    y = int(H * 0.64) - alt * len(linhas) // 2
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
    p = tmp / f"leg{i}.png"
    png_legenda(linhas, p)
    pngs.append(p)

entradas = ["-i", noite, "-i", amanhecer, "-i", original]
for p in pngs:
    entradas += ["-loop", "1", "-t", str(TOTAL), "-i", str(p)]

esc = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1,format=yuv420p"
filtro = [
    f"[0:v]trim=0:{A_DUR},setpts=PTS-STARTPTS,{esc},fade=t=in:st=0:d=0.6[va]",
    f"[1:v]trim=0:{B_DUR},setpts=PTS-STARTPTS,{esc}[vb]",
    f"[2:v]trim=11:15,setpts=PTS-STARTPTS,{esc}[vc]",
    "[va][vb]xfade=transition=fade:duration=0.5:offset=7.5[vab]",
    f"[vab][vc]xfade=transition=fade:duration=0.5:offset={A_DUR + B_DUR - 1.0}[vbase]",
]
atual = "vbase"
for i, (ini, fim, _) in enumerate(LEGENDAS):
    filtro.append(f"[{atual}][{3 + i}:v]overlay=0:0:enable='between(t,{ini},{fim})'[v{i}]")
    atual = f"v{i}"
# Som: música do vídeo 1 (0–15 s) + o começo dela de novo, com fusão; ambiente dos clipes baixinho.
filtro += [
    "[2:a]atrim=0:15,asetpts=PTS-STARTPTS[m1]",
    "[2:a]atrim=0:6,asetpts=PTS-STARTPTS[m2]",
    "[m1][m2]acrossfade=d=2[mus]",
    f"[mus]atrim=0:{TOTAL},afade=t=out:st={TOTAL - 1.5}:d=1.5,volume=1.0[musf]",
]
tem_audio = []
for idx, arq in ((0, noite), (1, amanhecer)):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", arq], capture_output=True, text=True)
    tem_audio.append("Audio:" in r.stderr)
if all(tem_audio):
    filtro += [
        f"[0:a]atrim=0:{A_DUR},asetpts=PTS-STARTPTS[aa]",
        f"[1:a]atrim=0:{B_DUR},asetpts=PTS-STARTPTS[ab]",
        "[aa][ab]acrossfade=d=0.5,volume=0.25[amb]",
        "[musf][amb]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[aout]",
    ]
else:
    filtro.append("[musf]loudnorm=I=-16:TP=-1.5:LRA=11[aout]")

cmd = ["ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", ";".join(filtro),
       "-map", f"[{atual}]", "-map", "[aout]", "-t", str(TOTAL),
       "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-profile:v", "high", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", saida]
subprocess.run(cmd, check=True)
print("ok", saida)
