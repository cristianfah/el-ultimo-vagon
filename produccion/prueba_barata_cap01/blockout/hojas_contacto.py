#!/usr/bin/env python3
"""Hoja de contacto de todos los planos de la escena de Blockout: un cuadro por plano en los tiempos dados
(fracción de la duración), con el id y el tiempo. Usa el CLI `canvas` (el lienzo tiene que estar abierto).
Uso: python3 -I hojas_contacto.py <planos.json> <carpeta_salida> [fracciones, p. ej. 0.15,0.85] [columnas]"""
import json, os, subprocess, sys
sys.path.append(os.path.expanduser("~/Library/Python/3.9/lib/python/site-packages"))
from PIL import Image, ImageDraw, ImageFont
planos, out = json.load(open(sys.argv[1])), sys.argv[2]
fr = [float(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "0.5").split(",")]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 11
os.makedirs(out, exist_ok=True)
try: f = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22)
except Exception: f = ImageFont.load_default()
cells = []
for p in planos["shots"]:
    sid = p["id"]; shot = sid.replace("_", "-") if sid != planos["shots"][0]["id"] else "shot-1"
    for x in fr:
        t = round(min(p["dur"] - 0.02, max(0.0, p["dur"] * x)), 3)
        png = os.path.join(out, f"{sid}_{int(x*100):02d}.png")
        subprocess.run(["canvas", "snapshot", "--shot", shot, "--t", str(t), "--out", png], capture_output=True, text=True, cwd=os.path.expanduser("~"))
        cells.append((f"{sid}  {t:.2f}s", png))
w, h = 216, 384; pad = 6; lab = 28
rows = (len(cells) + cols - 1) // cols
L = Image.new("RGB", (cols * (w + pad) + pad, rows * (h + lab + pad) + pad), (12, 12, 12)); d = ImageDraw.Draw(L)
for i, (txt, png) in enumerate(cells):
    x = pad + (i % cols) * (w + pad); y = pad + (i // cols) * (h + lab + pad)
    if os.path.exists(png): L.paste(Image.open(png).convert("RGB").resize((w, h)), (x, y))
    d.text((x + 4, y + h + 3), txt, fill=(235, 235, 235), font=f)
dst = os.path.join(out, "hoja_contacto.jpg"); L.save(dst, quality=88); print(dst, L.size)
