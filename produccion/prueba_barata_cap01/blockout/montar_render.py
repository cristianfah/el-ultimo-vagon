#!/usr/bin/env python3
"""Primer corte de la prueba barata: arma el capítulo plano por plano, en el orden del guion, cortando cada plano
de la toma de su llamada (sin el segundo de pre-roll). Donde no hay toma (Kling web pendiente, b1_f3) va el gris de
ese plano. Cada plano lleva una etiqueta chica con su id y de dónde salió.
Uso: python3 -E montar_render.py <planos.json> <llamadas.json> <render_dir> <planos_mp4_dir> <salida.mp4> <ffmpeg>"""
import json, os, subprocess, sys, tempfile

PREROLL, FPS, W, H = 1.0, 24, 480, 854
ELEGIDA = {"c05a": "seedance"}  # c05a se hizo en los dos; en el corte va Seedance


def main():
    planos, llamadas, rdir, gdir, out, ff = sys.argv[1:7]
    shots = json.load(open(planos))["shots"]
    calls = [c for c in json.load(open(llamadas)) if ELEGIDA.get(c["call"], c["model"]) == c["model"]]
    where = {}
    for c in calls:
        t = PREROLL
        for s in c["shots"]:
            where[s] = (c, t)
            t += next(p["dur"] for p in shots if p["id"] == s)
    grey = {f.split("_", 1)[1][:-4]: os.path.join(gdir, f) for f in os.listdir(gdir) if f.endswith(".mp4")}
    tmp = tempfile.mkdtemp()
    parts = []
    for k, p in enumerate(shots):
        sid, d = p["id"], p["dur"]
        c, t = where.get(sid, (None, 0.0))
        src = os.path.join(rdir, f"{c['call']}_{c['model']}.mp4") if c and c["model"] != "kling" else None
        if src and os.path.exists(src):
            label, inp = f"{sid} {c['model']}", ["-ss", f"{t:.3f}", "-t", f"{d + 0.2:.3f}", "-i", src]
            amap = ["-map", "0:a:0"]
        else:
            label = f"{sid} GRIS ({'kling pendiente' if c else 'post'})"
            inp = ["-t", f"{d + 0.2:.3f}", "-i", grey[sid], "-f", "lavfi", "-t", f"{d + 0.2:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
            amap = ["-map", "1:a:0"]
        part = os.path.join(tmp, f"{k:02d}.mp4")
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},tpad=stop_mode=clone:stop=2,"
              f"drawtext=text='{label}':x=8:y=8:fontsize=16:fontcolor=white:box=1:boxcolor=black@0.5")
        subprocess.run([ff, "-y", "-loglevel", "error", *inp, "-map", "0:v:0", *amap, "-vf", vf,
                        "-frames:v", str(round(d * FPS)), "-af", f"aresample=48000,apad,atrim=0:{d:.3f}",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-ac", "2", part],
                       check=True)
        n = int(subprocess.run([ff, "-i", part, "-map", "0:v", "-f", "null", "-"], capture_output=True, text=True)
                .stderr.rsplit("frame=", 1)[-1].split()[0])
        if n != round(d * FPS):
            print(f"  {sid}: {n} cuadros de {round(d * FPS)} ({label})")
        parts.append(part)
    lst = os.path.join(tmp, "lista.txt")
    open(lst, "w").write("".join(f"file '{x}'\n" for x in parts))
    subprocess.run([ff, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
    print(out, len(parts), "planos")


if __name__ == "__main__":
    main()
