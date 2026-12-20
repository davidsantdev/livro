"""Troca o selo de preço do fim dos vídeos do anúncio ("Livro digital · R$ 29,99") pelo preço novo.
Uso: python anuncios/trocar_preco_video.py "R$ 19,90"   (roda na raiz do repositório do livro; precisa do ffmpeg)
Gera anuncio-reels-1080x1920-novo-preco.mp4 e anuncio-cozinha-1080x1920-novo-preco.mp4 em anuncios/.
O selo original fica em x 202–877, y 1212–1289 (cor 231,198,121; Segoe UI Bold 59) e aparece com fade:
no vídeo reels aos 9,3–9,6 s e no da cozinha aos 14,75–15,0 s.
"""
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

preco = sys.argv[1] if len(sys.argv) > 1 else "R$ 19,90"
FFMPEG = "C:/Users/david/bin/ffmpeg"
pasta = Path(__file__).resolve().parent

selo = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
d = ImageDraw.Draw(selo)
d.rounded_rectangle([199, 1209, 880, 1292], radius=16, fill=(231, 198, 121, 255))
f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 59)
texto = f"Livro digital · {preco}"
d.text(((1080 - d.textlength(texto, font=f)) / 2, 1205), texto, font=f, fill=(30, 20, 4, 255))
png = Path(tempfile.gettempdir()) / "selo-preco-livro.png"
selo.save(png)

for nome, inicio, dur in [("anuncio-reels-1080x1920", 9.3, 0.3), ("anuncio-cozinha-1080x1920", 14.75, 0.25)]:
    entrada = pasta / f"{nome}.mp4"
    saida = pasta / f"{nome}-novo-preco.mp4"
    filtro = (f"[1:v]format=rgba,fade=in:st={inicio}:d={dur}:alpha=1[s];"
              f"[0:v][s]overlay=0:0:enable='gte(t,{inicio})':shortest=1[v]")
    subprocess.run([FFMPEG, "-loglevel", "error", "-y", "-i", str(entrada), "-loop", "1", "-framerate", "30", "-i", str(png),
                    "-filter_complex", filtro, "-map", "[v]", "-map", "0:a?", "-c:a", "copy",
                    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                    str(saida)], check=True)
    print("ok", saida.name)
