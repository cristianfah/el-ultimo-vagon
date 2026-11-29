#!/usr/bin/env python3
"""Páginas de storyboard por bloque (3300×2550): por plano, los cuadros A (inicio), B (medio) y C (final)
desde su cámara real, con título, línea de cámara y lo que pasa. Al pie, la leyenda de colores.
Uso: python3 -I storyboard_paginas.py <planos.json> <fichas.json> <carpeta_salida>"""
import json, os, subprocess, sys
sys.path.append(os.path.expanduser("~/Library/Python/3.9/lib/python/site-packages"))
from PIL import Image, ImageDraw, ImageFont
planos, fichas, out = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3]
os.makedirs(out, exist_ok=True)
F = lambda n: ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", n)
f_t, f_b, f_s = F(40), F(26), F(22)
LEY = fichas["leyenda"]
bloques = {}
for p in planos["shots"]: bloques.setdefault(p["id"][:2], []).append(p)
first = planos["shots"][0]["id"]
for b, ps in bloques.items():
    W, H = 3300, 2550
    pw, ph = 320, 569
    per_row = 3
    pages = [ps[i:i + per_row * 2] for i in range(0, len(ps), per_row * 2)]
    for pi, chunk in enumerate(pages):
        L = Image.new("RGB", (W, H), (245, 243, 238)); d = ImageDraw.Draw(L)
        d.text((60, 40), f"Cap. 1 · prueba barata · bloque {b[1]} — {fichas['bloques'][b]}" + (f" ({pi+1}/{len(pages)})" if len(pages) > 1 else ""), fill=(20, 20, 20), font=f_t)
        d.text((60, 100), fichas["layout"][b], fill=(60, 60, 60), font=f_s)
        for k, p in enumerate(chunk):
            sid = p["id"]; shot = "shot-1" if sid == first else sid.replace("_", "-"); fi = fichas["planos"][sid]
            col, row = k % per_row, k // per_row
            x0, y0 = 60 + col * 1070, 170 + row * 1110
            d.text((x0, y0), f"{sid.upper()} · {p['dur']:.1f} s", fill=(10, 10, 10), font=f_b)
            d.text((x0, y0 + 36), fi["camara"], fill=(70, 70, 70), font=f_s)
            for j, (lab, fr) in enumerate((("A", 0.08), ("B", 0.5), ("C", 0.92))):
                t = round(min(p["dur"] - 0.02, p["dur"] * fr), 3)
                png = os.path.join(out, f"{sid}_{lab}.png")
                if not os.path.exists(png):
                    subprocess.run(["canvas", "snapshot", "--shot", shot, "--t", str(t), "--out", png], capture_output=True, cwd=os.path.expanduser("~"))
                if os.path.exists(png):
                    L.paste(Image.open(png).convert("RGB").resize((pw, ph)), (x0 + j * (pw + 12), y0 + 80))
                d.text((x0 + j * (pw + 12) + 6, y0 + 86), f"{lab} {t:.1f}s", fill=(255, 255, 255), font=f_s)
            ty = y0 + 80 + ph + 14
            for line in fi["pasa"]:
                d.text((x0, ty), line, fill=(30, 30, 30), font=f_s); ty += 30
        y = H - 120
        d.text((60, y), "Cilindros = solo posición, mirada (cono) y recorrido. Cada número nuevo es un corte.", fill=(40, 40, 40), font=f_s)
        x = 60
        for name, c in LEY:
            d.rectangle([x, y + 40, x + 28, y + 68], fill=c); d.text((x + 36, y + 42), name, fill=(30, 30, 30), font=f_s); x += 36 + int(d.textlength(name, font=f_s)) + 30
        dst = os.path.join(out, f"storyboard_bloque{b[1]}" + (f"_{pi+1}" if len(pages) > 1 else "") + ".jpg")
        L.save(dst, quality=90); print(dst)
