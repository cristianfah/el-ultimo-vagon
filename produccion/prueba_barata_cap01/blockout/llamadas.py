#!/usr/bin/env python3
"""Llamadas de render de la prueba barata del cap. 1 (ruta mixta: H3 Max, Seedance 2.5 draft y Kling web).
Agrupa los planos en llamadas con cortes adentro, arma un prompt por llamada con la sintaxis de cada modelo
y corta el gris de cada llamada a la duración que pide el modelo, con 1 s de pre-roll (la vida ya andando).
Escribe prompts_llamadas.md y llamadas.json; los MP4 van a la carpeta de trabajo (no a git).
Uso: python3 -I llamadas.py <planos.json> <planos_mp4/> <salida_mp4/> <salida_texto/> <ffmpeg>"""
import json, math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fichas as F

FPS = 24
PREROLL = 1.0
# (llamada, planos, modelo). b1_f3 no se genera: es la imagen aprobada con «VAGÓN 2» en post.
CALLS = [
    ("c00a", ["b0_p1", "b0_p2"], "h3"),
    ("c00b", ["b0_p3", "b0_p4"], "h3"),
    ("c01", ["b1_p1", "b1_p2"], "h3"),
    ("c01f", ["b1_f1", "b1_f2"], "h3"),
    ("c02a", ["b2_p1", "b2_p2"], "kling"),
    ("c02b", ["b2_p3", "b2_p4"], "kling"),
    ("c03a", ["b3_p1", "b3_p2", "b3_p3"], "h3"),
    ("c03b", ["b3_p4", "b3_p5", "b3_p6"], "seedance"),
    ("c04a", ["b4_p1", "b4_p2", "b4_p3"], "h3"),
    ("c04b", ["b4_p4", "b4_p5", "b4_p6"], "seedance"),
    ("c05a", ["b5_p1", "b5_p2", "b5_p3"], "seedance"),
    ("c05b", ["b5_p4", "b5_p6", "b5_p7"], "h3"),
    ("c05i", ["b5_p5"], "h3"),
    ("c06a", ["b5_p8", "b5_p9", "b6_p1"], "seedance"),
    ("c06b", ["b6_p2", "b6_p3"], "h3"),
    ("c07a", ["b7_p1", "b7_p2", "b7_p3"], "kling"),
    ("c07b", ["b7_p4", "b7_p5", "b7_p6"], "kling"),
]
COMPARE = [("c05a", "h3")]  # la misma llamada en el modelo barato, para comparar acción

MODEL = {
    "h3": dict(name="H3 Max (fal)", endpoint="minimax/h3-max/reference-to-video", img="Image {n}", vid="Video 1",
               dur=lambda s: max(2.0, round(s, 2)), usd_s=0.05,
               params=dict(resolution="480P", aspect_ratio="9:16", prompt_expansion_mode="disabled")),
    "seedance": dict(name="Seedance 2.5 draft 480p (fal)", endpoint="bytedance/seedance-2.5/us/reference-to-video",
                     img="@Image{n}", vid="@Video1", dur=lambda s: max(4, math.ceil(s - 1e-6)),
                     usd_s=2 * 0.2205 * 0.0128 / 0.0214,  # con video se cobra entrada + salida (página de fal, 29-nov)
                     params=dict(draft=True, aspect_ratio="9:16", generate_audio=True, task="reference")),
    "kling": dict(name="Kling 4.0 (web, créditos de bonificación)", endpoint="kling web · Omni-Ref",
                  img="Image {n}", vid="Video 1", dur=lambda s: max(3, math.ceil(s - 1e-6)), cred_s=12,
                  params=dict(resolution="720p", aspect_ratio="9:16", native_audio=True)),
}
MAX_IMG = {"h3": 9, "seedance": 30, "kling": 10}
CAST2REF = {"MARTINA": "HOJA_martina", "TOMÁS": "HOJA_tomas", "CARMEN": "HOJA_carmen", "IVÁN": "HOJA_ivan",
            "HUGO": "HOJA_hugo", "DIEGO": "ESTADO_diego_mojado_herido_v3"}


def merge_cast(fs):
    """Une el reparto de los planos sin repetir: «MARTINA» gana sobre «MARTINA (hands only)»."""
    out = []
    for f in fs:
        for c in f["cast"]:
            base = c.split(" (")[0]
            same = [k for k, o in enumerate(out) if o.split(" (")[0] == base]
            if not same:
                out.append(c)
            elif c == base:
                out[same[0]] = base
    return out


def cam_line(c):
    """Checklist del prompter: cámara fija o en mano explícita, y «no push-in» cuando no hay movimiento."""
    if "locked off" in c and "push" not in c:
        c = c.rstrip(".") + ". No push-in, no drift."
    return c


def shots_of(planos):
    return {p["id"]: p for p in planos["shots"]}


def call_prompt(cid, ids, model, S):
    M = MODEL[model]
    fs = [F.P[i] for i in ids]
    blocks = sorted({i[:2] for i in ids})
    raw = sum(S[i]["dur"] for i in ids)
    dur = M["dur"](raw + PREROLL)
    cast = merge_cast(fs)
    need = {CAST2REF[c.split(" (")[0]] for c in cast if c.split(" (")[0] in CAST2REF}
    refs = sorted({r for f in fs for r in f["refs"]} | need, key=lambda r: F.ORDER.index(r) if r in F.ORDER else 99)
    assert len(refs) <= MAX_IMG[model], (cid, model, len(refs))
    ints = " / ".join(dict.fromkeys(F.INT[b] for b in blocks))
    L = [f"[EUV CAP01 - {cid.upper()} - {ints} - NIGHT - {len(ids)} SHOT{'S' if len(ids) > 1 else ''} IN ONE TAKE"
         f"{', HARD CUTS' if len(ids) > 1 else ''} - {dur:g}s - REAL TIME 24 FPS, NO SLOW MOTION - 9:16 - prueba barata v1]", "",
         "REFERENCES"]
    L += [f"{M['img'].format(n=k + 1)} ({r}): {F.ROLE(r)}." for k, r in enumerate(refs)]
    L += [f"{M['vid']}: the grey previz of this take, rendered from the real cameras and lenses, with the cuts at the same frames: "
          "camera, framing, blocking, screen direction and timing only.", ""]
    L += [f"CAST LOCK: ONLY {', '.join(cast) if cast else 'NO PEOPLE'}. NOBODY LOOKS INTO THE LENS.", ""]
    for b in blocks:
        L += [f"SCENE AND FLOOR PLAN{' (' + F.INT[b] + ')' if len(blocks) > 1 else ''}", F.PLAN[b]]
    L += [""]
    for b in blocks:
        L += [f"LIGHT{' (' + F.INT[b] + ')' if len(blocks) > 1 else ''}", F.LIGHT[b]]
    L += ["", "TIMELINE"]
    t = PREROLL
    L.append(f"0.0–{PREROLL:.1f}s: life already under way in the first shot's framing, nobody frozen; this second is trimmed in the edit.")
    for k, (i, f) in enumerate(zip(ids, fs)):
        d = S[i]["dur"]; end = t + d
        last = k == len(ids) - 1
        tail = f" (holds to {dur:g}s)" if last and dur - end > 0.05 else ""
        L += ["", f"SHOT {k + 1} · {t:.1f}–{end:.1f}s{tail} · {i}",
              f"CAMERA: {cam_line(f['cam_en'])}", f"ACTION: {f['action']}"]
        if f["marks"]:
            L.append(f"DIRECTION: {f['marks']}")
        if not last:
            L.append(f"HARD CUT at {end:.1f}s, exactly where {M['vid']} cuts.")
        t = end
    gaits = [f"{g}: {v}" for g, v in F.GAIT.items() if any(g in c for c in cast)]
    if gaits:
        L += ["", "Gait, always the same words: " + "; ".join(gaits) + "."]
    L += ["", "AUDIO (native, generated by the model)"]
    t = PREROLL; speakers = set()
    for i, f in zip(ids, fs):
        if f["dialogue"]:
            for who, tt, line, how in f["dialogue"]:
                L.append(f"At {t + tt:.1f}s {who} says in Spanish: «{line}» — {how}.")
                speakers.add(who.split(" ")[0])
        t += S[i]["dur"]
    if speakers:
        L.append("AUDIO LOCK: " + " | ".join(f"{w}: {F.VOICE[w]}" for w in sorted(speakers) if w in F.VOICE)
                 + ". Never Mexican, neutral or Spain Spanish. Whoever is not speaking keeps the mouth closed.")
    else:
        L.append("No dialogue in this take.")
    L.append("Sound, in order: " + " / ".join(f["sound"].rstrip(".") for f in fs) + ".")
    L += ["", "Colored cylinders are blocking only: position, facing and path; body, face and acting come from the character references.",
          f"Follow {M['vid']} for camera position, framing, screen direction, cut points and timing; its grey surfaces, flat colours and cone noses are planning marks only.",
          "No music. No subtitles, no captions, no on-screen text."]
    return "\n".join(L), dur, raw, refs


def cut_grey(ids, S, mp4dir, out, dur, ff):
    files = {f.split("_", 1)[1][:-4]: os.path.join(mp4dir, f) for f in os.listdir(mp4dir) if f.endswith(".mp4")}
    args, fl = [ff, "-y", "-loglevel", "error"], []
    for k, i in enumerate(ids):
        n = round(S[i]["dur"] * FPS)
        args += ["-i", files[i]]
        fl.append(f"[{k}:v]trim=end_frame={n},setpts=PTS-STARTPTS,fps={FPS}[v{k}]")
    total = round(dur * FPS); body = sum(round(S[i]["dur"] * FPS) for i in ids); pre = round(PREROLL * FPS)
    post = max(0, total - body - pre)
    fl.append("".join(f"[v{k}]" for k in range(len(ids))) + f"concat=n={len(ids)}:v=1:a=0,"
              f"tpad=start={pre}:start_mode=clone:stop={post}:stop_mode=clone,trim=end_frame={total}[o]")
    args += ["-filter_complex", ";".join(fl), "-map", "[o]", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
             "-crf", "20", "-r", str(FPS), out]
    subprocess.run(args, check=True)


def main():
    planos = json.load(open(sys.argv[1])); mp4dir, outmp4, outtxt, ff = sys.argv[2:6]
    S = shots_of(planos)
    os.makedirs(outmp4, exist_ok=True)
    rows, payloads = [], []
    D = ["# Prompts por llamada · ruta mixta · prueba barata del cap. 1", "",
         "**No se envían sin el OK de Cristián.** Una llamada = varios planos con cortes adentro, sobre el gris de esa llamada "
         "(`<llamada>_<modelo>.mp4`, en el Drive), con 1 s de pre-roll al inicio que se corta en el montaje. "
         "Los prompts salen de las fichas de `prompts_video.md`; solo cambia cómo cada modelo nombra sus referencias.", ""]
    for cid, ids, model in CALLS + [(c, [i for cc, ii, _ in CALLS if cc == c for i in ii], m) for c, m in COMPARE]:
        M = MODEL[model]
        text, dur, raw, refs = call_prompt(cid, ids, model, S)
        mp4 = f"{cid}_{model}.mp4"
        cut_grey(ids, S, mp4dir, os.path.join(outmp4, mp4), dur, ff)
        cost = f"{M['cred_s'] * math.ceil(dur)} créditos" if "cred_s" in M else f"~{M['usd_s'] * dur:.2f} USD"
        rows.append((cid, model, ids, raw, dur, cost, len(refs)))
        payloads.append(dict(call=cid, model=model, endpoint=M["endpoint"], shots=ids, duration=dur, video_ref=mp4,
                             image_refs=refs, params=M["params"], prompt=text))
        D += [f"## {cid} · {M['name']} · {dur:g} s · {cost}", "", f"Planos: {' · '.join(ids)} · gris: `{mp4}`", "",
              "```text", text, "```", ""]
    usd = sum(MODEL[m]["usd_s"] * d for _, m, _, _, d, _, _ in rows if "usd_s" in MODEL[m])
    cred = sum(MODEL[m]["cred_s"] * math.ceil(d) for _, m, _, _, d, _, _ in rows if "cred_s" in MODEL[m])
    T = ["| Llamada | Modelo | Planos | Planos (s) | Pedido (s) | Imágenes | Costo |", "|---|---|---|---:|---:|---:|---:|"]
    T += [f"| {c} | {MODEL[m]['name']} | {' · '.join(i)} | {r:.1f} | {d:g} | {n} | {k} |" for c, m, i, r, d, k, n in rows]
    T += [f"| **Total** | | | | | | **~{usd:.2f} USD + {cred} créditos** |", "",
          "H3 Max: más el extra de tokens del video de referencia sobre 4.096, que fal no publica; el resultado trae `reference_tokens`. "
          "Seedance draft: el precio de 480p con video (entrada + salida); que draft cueste igual no está verificado. "
          "Kling web: 12 créditos/s medido por el MCP; en la web está sin verificar.", ""]
    D[5:5] = T
    open(os.path.join(outtxt, "prompts_llamadas.md"), "w").write("\n".join(D))
    json.dump(payloads, open(os.path.join(outtxt, "llamadas.json"), "w"), ensure_ascii=False, indent=1)
    print("\n".join(T[:-1]))


if __name__ == "__main__":
    main()
