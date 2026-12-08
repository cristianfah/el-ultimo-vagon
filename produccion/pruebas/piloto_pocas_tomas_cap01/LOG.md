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

---

## Tanda 2: hojas de personaje v2 y sets (Nano Banana 3, 8-dic-2026)

**OK de Cristian:** sí ("OK", estimado ~0,65 USD de lista).
**Modelo:** `google/nano-banana-3/edit`, 2K, PNG, 1 imagen por llamada. Hojas en 16:9 con 1 referencia (la hoja v1 del personaje); sets en 9:16 con 2 referencias (planchas F aprobadas).
**Prompts completos y URLs de referencia:** `prompts_tanda2.md`.
**Costo:** ~0,068 USD de lista por hoja (1 ref) y ~0,07 por set (2 refs): **~0,65 USD de lista en total**. El MCP de fal no muestra el cobro real; queda pendiente de confirmar en el panel de fal (Billing → Usage).

| Asset | request_id | Salida | Drive | Veredicto |
|---|---|---|---|---|
| HOJA_martina_v2 | 01a257da-3ad5-7c13-a344-79b269b79264 | 2720×1530 | 1CbliRbiwmyh0St6C08keDR23NpRU5cRO | **Aceptada.** Tres vistas, abrigo gris, suéter avena, bolso cruzado y botas iguales en las tres. |
| HOJA_tomas_v2 | 01a257da-3a96-7d62-8755-c63fb9193d11 | 2720×1530 | 16bg6kbXdNkMwZ-I8mxeaqxcLX8bvwlLw | **Aceptada.** Parka azul, suéter gris y lentes consistentes. Se ve algo "catálogo"; sirve como referencia. |
| HOJA_diego_v2_cap01 | 01a257da-3ad1-7e60-947c-938a520ec9e9 | 2720×1530 | 1WubESNnYTNe27Wju3hr9xRAQimXoapxN | **Aceptada.** La manga rota con manchas oscuras está en el brazo DERECHO en el frente y en la espalda; el perfil muestra el lado izquierdo, limpio. Mochila consistente. |
| HOJA_carmen_v2 | 01a257da-3ad5-7c13-a344-79a000bf9ccb | 2720×1530 | 1uhEsCB5ZwcdRDxHtQ8gpEMtB0GeOr2ai | **Aceptada.** Abrigo café, uniforme celeste, bolsa de tela y zapatos blancos iguales en las tres. |
| HOJA_ivan_v2 | 01a257da-3acb-7d31-ae3e-81499c07260a | 2720×1530 | 1FQo53plY8bHa3IIgkFC2l1VV3niGdyJt | **Aceptada.** Chaqueta con bandas reflectantes, polerón gris y botas con barro consistentes. |
| HOJA_hugo_v2 | 01a257da-3ad5-7e20-998d-bca7a0452f75 | 2720×1530 | 1mWQ04UwPIAehvQP_VFdgLpsvDym1Vier | **Aceptada.** Uniforme azul con gorra, silbato y llaves; sin logos ni insignias. |
| SET_v5_hacia_atras | 01a257da-3ad7-7ed1-8b94-7170b3a740ec | 1530×2720 | 1CaoH9FlKdsS3Z7auCqK1F2L9TuSeHzw- | **Aceptada.** Ámbar bajo, solo luces prácticas, respaldos hacia cámara. |
| SET_v5_contraplano | 01a257da-3ad5-7cc1-bdfc-399ec04ffa83 | 1530×2720 | 1lkpbClfmaY0cuJdvPYzK7YbxIYyEXOmE | **Aceptada con nota.** Los asientos quedan de frente (el contraplano se lee por la orientación de los asientos), pero la puerta del fondo es la misma que en la otra toma: el modelo no inventó un extremo distinto. Sirve porque el vagón es simétrico. |
| SET_ultimo_vagon_rojo | 01a257da-3d7b-7e31-b3e2-2bd21e0a8017 | 1530×2720 | 1akDHR-QYAqHjK2hRFGxeiStdJv4PZUd1 | **Aceptada.** Rojo de emergencia con un tubo frío sobre la puerta, como pide la tabla "Estado del mundo" de la v10. |

**Perfiles:** los seis miran a la izquierda de pantalla, como pedía el prompt.

Tableros de revisión en el Drive: `tanda2_hojas_board.jpg` (1u0k9W6C6J5aVcSe7ZCdu7p7uq-BaLL7E) y `tanda2_sets_board.jpg` (1wwLg18I-1z6sGezuyD2IWw01Fi04gXap).

---

## Toma de prueba T2: bloques 5 a 7 en HappyWan (8-dic-2026)

**OK de Cristian:** sí ("dale", estimado ~6,2 USD de lista).
**Modelo:** `alibaba/happy-wan/reference-to-video`, 720p, 9:16, 31 s, audio nativo (sin audio de referencia). request_id `01a257e2-4727-7d52-a98b-6a670eb0f2cd`, submission_key `euv-ppt-T2-happywan-720-v1`.
**Referencias:** 12 imágenes (6 hojas v2, llave, palma de Carmen, 4 cuadros de luz y set) y el gris del tramo como Video 1. Prompt completo y URLs: `prompt_T2.md`.
**Costo de lista:** 31 s × 0,10 + 31 s de video de entrada × 0,10 ≈ 6,2 USD. Cobro real: pendiente del panel de fal.
**Resultado: RECHAZADA, sin salida.** Después de ~30 min en render (enviada ~22:59 UTC, resuelta antes de las 23:40 UTC), fal devolvió HTTP 422 `content_policy_violation`: "The content could not be processed because it contained material flagged by a content checker". El sistema no dice qué parte lo activó (prompt, imágenes o video). No hay video que revisar ni comparar con el render v1.
**Cobro:** desconocido; hay que ver en el panel de fal si se cobró la llamada fallida.
**Qué no se hace:** no se reenvía la misma entrada; un nuevo intento requiere una versión revisada y el OK de Cristian.
