# Plan de pocas tomas · cap. 1 (8-dic-2026)

Motor: **HappyWan** `alibaba/happy-wan/reference-to-video` en fal. Fijos en toda llamada: `resolution: "720p"` (OK de Cristián, 8-dic), `aspect_ratio: "9:16"`, `duration` explícita, `audio: true`.

**Audio: el nativo del modelo, sin audio de referencia** (decisión de Cristián, 8-dic). No se manda `reference_audio_urls`. Las voces salen del modelo guiadas por el AUDIO LOCK de `produccion/voces.md` (acento santiaguino suave, nunca mexicano, neutro ni de España; quien no habla tiene la boca cerrada).

Gris y tiempos: `produccion/prueba_barata_cap01/blockout/planos.json` (rama `claude/prueba-barata-cap01`), 43 planos, 71,5 s. Cada llamada recibe como `Video 1` el gris de su tramo con **1 s de pre-roll** (se corta en montaje).

## Agrupación: 3 llamadas

| Llamada | Planos | Lugares (set y luz por plano) | Gris (s) | Pedido (s) | Costo lista 720p |
|---|---|---|---|---|---|
| **T1** | b0_p1–p4 · b1_p1 · b1_p2 · b2_p1–p4 · b3_p1–p6 · b4_p1–p6 (22 planos) | Vagón 2 ámbar bajo (b0, b1, b3) · Vagón 5 ámbar (b2) · Vagón 5 ámbar → rojo (b4) | 39,3 + 1 = 40,3 | 41 | 41 × 0,10 + 40,3 × 0,10 ≈ **8,1 USD** |
| **T1f** | b1_f1 · b1_f2 (flashes del rapto) | Cuarto del rapto, luz cenital dura y fría | 1,4 + 1 = 2,4 | 3 | 3 × 0,10 + 2,4 × 0,10 ≈ **0,55 USD** |
| **T2** | b5_p1–p9 · b6_p1–p3 · b7_p1–p6 (18 planos) | Fuelle rojo (b5) · Último vagón rojo con tubo frío (b6, b7) | 30,0 + 1 = 31,0 | 31 | 31 × 0,10 + 31 × 0,10 ≈ **6,2 USD** |
| — | b1_f3 (pantalla «VAGÓN 2») | Fuera del render: imagen aprobada + texto en post | — | — | 0 |

**Total del capítulo: ~14,9 USD de lista** (~7,4 si el 50% de lanzamiento aplica hasta el ~14-dic). Precio por segundo de salida y por segundo de video de entrada, ambos a la tarifa de 720p (estimador de fal, 8-dic). Las imágenes de referencia no se cobran.

**Por qué así:**
- 71,5 s / 45 s obliga a 2 como mínimo. El corte va en el bloque 5 (0:41,5): es el cambio de lugar más grande (salen del vagón 5 al fuelle) y deja las dos tomas bajo 45 s.
- Los flashes del cuarto van aparte: en el render v1 el cuarto de concreto se coló en el tren (c01). Lección 2 del traspaso: no mezclar dos lugares en una llamada. Son 1,4 s; una llamada de 3 s cuesta poco.
- b1_p1 y b1_p2 (Martina en la puerta del vagón 2) quedan en T1 porque son el mismo vagón y la misma luz que b0 y b3.

## Qué lleva cada llamada

1. `reference_video_urls`: el gris del tramo (con pre-roll). En T1 se concatena el gris sin los flashes.
2. `reference_image_urls`, siempre en el mismo orden y con el mismo nombre: hojas nuevas (3 vistas) de los personajes que aparecen en el tramo, luego las imágenes del set del tramo, luego props (maletín, llave) si el tramo los usa. Nada de cuadros de luz F0x cuando el gris ya da el encuadre.
3. Prompt con: encabezado tipo guion; roles de cada referencia; LOCKs; **por plano**: tiempo (`CUT n (a to b s)`), cámara, `SET:` y `LIGHT:` del plano, `IN FRAME:` solo con quienes están, acción con tarea física, marca del guionista ([R], [D], [T], [E], [S]); AUDIO LOCK de quienes hablan en el tramo; cierre fijo (cilindros, Video 1, sin música ni texto).
4. Las reglas de dirección de `reglas_direccion.md` (sirlifehacker, 24 reglas), por plano donde correspondan.
5. Nadie mira a cámara. Sin first/last frame ni keyframes interpolados: solo omni-referencia (imágenes + gris).

## Toma de prueba

**T2** (bloques 5–7): acción rápida con 9 planos cortos, cambio de lugar fuelle → último vagón y el diálogo de Diego y Tomás. Si T2 sale, T1 (más tranquila) debería salir. Costo: **~6,2 USD de lista**; necesita OK explícito antes de lanzarla. Se compara lado a lado contra el corte del render v1 (`corte_v1_liviano.mp4`, Drive) en el mismo tramo.
