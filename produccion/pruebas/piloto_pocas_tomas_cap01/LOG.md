# Log de generaciones · piloto de pocas tomas cap. 1

Cuenta fal de Cristián vía MCP. Costos "est." = estimador de fal a precio de lista; el cobro real no aparece en el historial del MCP (ver panel de fal).

## Tanda 1 · comparación Nano Banana 3 vs Seedream 5.5 (8-dic, OK de Cristián: "si comparemos")

Mismo prompt y mismas referencias en los dos modelos. Referencias: URLs de fal del render v1 (`estado_fal_render_v1.json` en el Drive), todavía vivas el 8-dic.

| # | Modelo | request_id | Parámetros | Referencias | Costo est. | Veredicto |
|---|---|---|---|---|---|---|
| 0 | `google/nano-banana-3/edit` | `01a257d2-f797-7332-a7e2-281ff04ec083` | 2K, 16:9, png, thinking medium (defecto) | Image 1 = `HOJA_martina` v1 | ~0,068 | **Gana.** Tres vistas coherentes entre sí (abrigo con mangas en las tres, bolso igual), cuerpo y cara fieles a la hoja v1. Mangas del suéter asoman pero no cubren las manos |
| 1 | `bytedance/seedream/v5.5/edit` | `01a257d2-f794-7de0-a3a6-546054f4ba67` | 2752×1536, png, sin marca de agua | Image 1 = `HOJA_martina` v1 | 0,0645 | Rechazada. Piel algo más natural, pero **error de vestuario**: de frente y de perfil el abrigo queda sin mangas (el suéter va por fuera) y de espalda tiene mangas. Las vistas no son el mismo vestuario |
| 2 | `google/nano-banana-3/edit` | `01a257d2-f797-7332-a7e2-280bcaf12456` | 2K, 16:9 | Image 1 = `F08_v2_ambar_bajo`, Image 2 = `F09_ambar_asiento_pareja` | ~0,07 | Empate. Set fiel a F08/F09. El panel 2 (contraplano) se parece demasiado al 1 |
| 3 | `bytedance/seedream/v5.5/edit` | `01a257d2-f799-7e91-8d0f-5da0031ebe57` | 2752×1536 | mismas que #2 | 0,0765 | Empate. Panel 3 algo más rico; freno rojo bien ubicado. Mismo problema de contraplano |

**Prompts** (completos, idénticos en ambos modelos):

```
Character reference sheet of the same woman shown in Image 1. Her face, hair, body and wardrobe must match Image 1 exactly; only the photography changes. Photorealistic costume-fitting photo shot on a 50mm lens, like a real film production wardrobe test, not a fashion shoot.

Layout: exactly three full-body views side by side, same scale and same camera distance, head to boots fully visible, on a plain mid-grey seamless backdrop: LEFT PANEL front view, MIDDLE PANEL left profile view (she faces screen left), RIGHT PANEL back view.

Martina, 29, Chilean woman, slim average build, shoulder-length dark brown wavy hair slightly messy, tired eyes with faint dark circles, no makeup, a small mole on her left cheekbone. Wardrobe: oversized oat-colored chunky knit sweater with the sleeves pulled down over her hands, long open charcoal-grey wool coat with slight pilling, dark straight jeans, worn brown leather ankle boots, small brown leather crossbody bag on her right hip.

Pose: relaxed neutral standing, arms down, shoulders slightly hunched as if cold, weight on one leg, not a model pose. Neutral expression, gaze level and slightly off-lens.

Light: soft diffused key from front left, gentle fill, natural falloff. Real skin texture with pores and slight unevenness, real fabric wrinkles and wool fibers, no retouching, no beauty filter, no plastic skin.

No text, no labels, no numbers, no borders, no extra people, no props in hands.
```

```
Location reference sheet of the same train car interior shown in Image 1 and Image 2. Keep its architecture, materials and amber night lighting exactly; only make it more physically real and lived-in. Photorealistic location-scout photographs, 28mm lens, eye level 1.5 m.

Layout: exactly three vertical 9:16 panels side by side separated by thin plain grey gutters, all the same car, same lighting:
PANEL 1: from the front of the car looking straight down the central aisle to the rear door with its small square window.
PANEL 2: reverse angle from the rear door looking down the aisle to the front door.
PANEL 3: side view across the aisle at a pair of window seats, curtain half drawn, rain streaks on the black window.

Set: an old regional night train from the 1980s, worn dark navy upholstered seats in pairs on both sides of a central aisle, chrome grab handles, beige fabric curtains, metal overhead luggage racks, rubber floor with a ribbed center strip, painted metal end doors with rivets, a red emergency brake handle on the wall next to the rear door. Scuffs, worn fabric on armrests, fingerprints on the windows, dust in the corners.

Light: only practical sources: small warm amber reading lamps under the luggage racks, pools of light on the aisle, deep shadows between seats, black night outside the windows. No sunlight, no fill.

Empty car, no people. No text, no labels, no signage text, no borders.
```

**Elección: Nano Banana 3.** Lo que más importa en una hoja es que las tres vistas sean la misma persona con la misma ropa, y ahí Seedream falló en el primer intento. En el set no hay diferencia, así que conviene un solo modelo para todo. Para el contraplano del vagón, pedirlo en una imagen aparte en vez de un panel.

Archivos en el Drive: `cmp_*.png` y `comparacion_nb3_vs_seedream.jpg`.

Total de la tanda: **~0,28 USD de lista** (estimado; cobro real pendiente del panel de fal).
