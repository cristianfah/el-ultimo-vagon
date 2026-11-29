# Propuesta de render · prueba barata del cap. 1

29-nov-2026. **Nada se genera sin el OK de Cristián.** Costos de Kling medidos en el piloto (10 de noviembre); los de Seedance son estimados con el precio de fal.

## Saldo de Kling: dos bolsas

En la web de Kling (29-nov, 01:46) la cuenta tiene **3.242 créditos = 0 de plan + 176 de recarga + 3.066 de bonificación** (3.000 regalados el 17-nov, que vencen el **18-dic-2026**, y 66 mensuales que vencen el 30-dic).

El MCP (`query_membership_and_credits`) ve solo **176**, plan NORMAL. Calza con la recarga: la web avisa que los créditos de bonificación sirven «solo en las plataformas de Kling AI», o sea, en la web y la app, no por el MCP.

- **Por el MCP:** caben 176 créditos (14 s con video de referencia).
- **En la web de Kling:** caben los 3.066 de bonificación, que alcanzan para el capítulo completo con dos tomas en las llamadas con voz. Pero cada llamada hay que subirla a mano en la web (o la manejo yo en el Chrome de Cristián, con su OK por cada envío).
- **Sin verificar:** que la web cobre lo mismo que el MCP (12 créditos/s con video) y que tenga el mismo modo Omni-Ref con `video_1`. Se ve en la primera llamada.

## Cómo se agrupa el render

Los 43 planos van en 17 llamadas, cada una con los cortes adentro. Kling pide mínimo 3 s y Seedance mínimo 4 s, así que los planos cortos van juntos. F3 (la pantalla) no se genera: es la imagen aprobada con el texto en post.

| Llamada | Planos | Planos (s) | Kling (s) | Seedance (s) | Diálogo nativo |
|---|---|---:|---:|---:|---|
| c00a | b0_p1 · b0_p2 | 3,0 | 3 | 4 | — |
| c00b | b0_p3 · b0_p4 | 3,0 | 3 | 4 | — |
| c01 | b1_p1 · b1_p2 | 1,8 | 3 | 4 | — |
| c01f | b1_f1 · b1_f2 | 1,4 | 3 | 4 | — |
| c02a | b2_p1 · b2_p2 | 4,5 | 5 | 5 | Tomás, Martina |
| c02b | b2_p3 · b2_p4 | 7,0 | 7 | 7 | Tomás, Martina |
| c03a | b3_p1 · b3_p2 · b3_p3 | 5,0 | 5 | 5 | — |
| c03b | b3_p4 · b3_p5 · b3_p6 | 4,0 | 4 | 4 | — |
| c04a | b4_p1 · b4_p2 · b4_p3 | 4,5 | 5 | 5 | — |
| c04b | b4_p4 · b4_p5 · b4_p6 | 6,5 | 7 | 7 | Hugo |
| c05a | b5_p1 · b5_p2 · b5_p3 | 3,8 | 4 | 4 | — |
| c05b | b5_p4 · b5_p6 · b5_p7 | 4,2 | 5 | 5 | — |
| c05i | b5_p5 | 1,0 | 3 | 4 | — |
| c06a | b5_p8 · b5_p9 · b6_p1 | 4,3 | 5 | 5 | — |
| c06b | b6_p2 · b6_p3 | 3,5 | 4 | 4 | — |
| c07a | b7_p1 · b7_p2 · b7_p3 | 7,3 | 8 | 8 | Diego |
| c07b | b7_p4 · b7_p5 · b7_p6 | 5,9 | 6 | 6 | Tomás |
| **Total** | 42 planos | | **80** | **85** | 5 llamadas con voz |

## Lo más barato: Kling 720p por el MCP

- **Ruta:** Kling 4.0 Omni-Ref a 720p, el MP4 del gris de cada llamada como `video_1`, hojas de personaje, `enable_audio: true` para las voces nativas, sin `audio_1`.
- **Costo medido:** 12 créditos por segundo con video de referencia → **80 s × 12 = 960 créditos por toma** del capítulo; con dos tomas en las 5 llamadas con voz (33 s), **1.356 créditos**.
- **Kling por fal** (sin créditos): unos 0,188 USD por segundo con video de referencia → ~15 USD por toma. Pero Kling en fal no tiene campo de audio y no está verificado que genere voz: sirve solo para las 12 llamadas sin diálogo.

## La prueba de 4 s primero (planos difíciles)

Cinco tramos de 4 s, elegidos porque son donde más puede fallar: voces nativas en español chileno, el barrido, la acción en el fuelle, la mano en la puerta y el plano de escucha.

| Prueba | Tramo | Qué se mide | Kling 720p (MCP) | Seedance 2.5 480p draft (fal) |
|---|---|---|---:|---:|
| 1 | c02a 0–4 s | Voz nativa de Tomás y Martina: acento, boca, quién calla | 48 créditos | ~1,1 USD |
| 2 | c04b 1,5–5,5 s | Barrido a Hugo con el MP4 del gris; su grito nativo | 48 | ~1,1 |
| 3 | c05a 0–4 s | Cerradura, portazo y vidrio en el fuelle | 48 | ~1,1 |
| 4 | c06a 0–4 s | Hugo aplasta la mano y cierra con llave; la cara en la ventanita | 48 | ~1,1 |
| 5 | c07a 3–7 s | Diego grita detrás del vidrio; el parpadeo único de Martina | 48 | ~1,1 |
| **Total** | | | **240 créditos** | **~5,3 USD** |

- **Por el MCP (176 créditos) solo caben 3 de las 5 pruebas.** En la web de Kling caben las cinco con los créditos de bonificación (240 de 3.066). Propongo las cinco en Kling (web, o 1, 2 y 5 por el MCP si se prefiere no tocar la web) y las cinco en Seedance draft.
- **Seedance 2.5 draft:** 480p, `draft: true`, el MP4 del gris en `video_urls`, voces nativas (`generate_audio: true`), sin primer fotograma. Precio estimado con video de referencia: ~0,265 USD por segundo generado. **Que el modo draft cueste igual que 480p normal no está verificado**; se mide en la primera llamada.
- Se compara lado a lado: ¿sigue la cámara del gris?, ¿los cuerpos salen bien desde cilindros sin cuerpo?, ¿el acento es chileno y se repite igual entre planos?, ¿quien no habla tiene la boca cerrada?

## El capítulo completo, después de la prueba

| Ruta | Costo de una toma | Con 2 tomas en las llamadas con voz |
|---|---|---|
| Kling 720p MCP (todo) | 960 créditos | 1.356 créditos |
| Kling en las 5 con voz + Kling por fal en las 12 sin voz | 396 créditos + ~8,8 USD | 792 créditos + ~8,8 USD |
| Seedance 2.5 480p draft (todo) | ~22,5 USD | ~31 USD |

**Mi recomendación:** Kling 720p para todo en la web, con los créditos de bonificación (1.356 de 3.066, antes del 18-dic): no cuesta plata. Seedance draft queda como comparación y como respaldo en las tomas donde Kling falle la voz.

## Ruta mixta pedida por Cristián (29-nov)

Precios leídos hoy en las páginas de fal. El de H3 Max no incluye un extra por el video de referencia: fal no publica cuántos tokens cuenta un video. El resultado trae `reference_tokens`, así que se mide en la primera llamada.

| Modelo | Llamadas | Seg. | Tarifa | Costo |
|---|---|---:|---|---:|
| **H3 Max** (fal, barato) | c00a · c00b · c01 · c01f · c03a · c04a · c05b · c05i · c06b | 29,2 | 0,05 USD/s a 480p · 0,08 a 768p (+ tokens de referencia sobre 4.096) | **1,5 USD** a 480p · **2,3 USD** a 768p |
| **Seedance 2.5** (fal, detalle y movimiento) | c03b (el infectado se lanza) · c04b (Hugo y la estampida) · c05a (la llave, el vidrio revienta, el brazo agarra a Carmen) · c06a (Hugo aplasta la mano, la cara en el vidrio) | 20 | con video de referencia se cobra entrada + salida: ~0,26 USD/s a 480p o draft · ~0,57 a 720p | **5,3 USD** draft · **11,3 USD** 720p |
| **Kling 4.0** (web, créditos de bonificación) | c02a · c02b · c07a · c07b (las escenas con diálogo) | 26 | 12 créditos/s (medido por el MCP; en la web está sin verificar) | **312 créditos** |
| Comparación | c05a también en H3 Max 768p | 4 | | 0,3 USD |

- **Total de una toma:** ~7,9 USD + 312 créditos con Seedance draft, o ~13,9 USD + 312 créditos con Seedance 720p. Si se toma el draft, los planos buenos se pueden completar a 1080p con su `draft_id` (14 días). El precio de completar no está publicado.
- **Más barato aún:** Seedance 2.5 Flash, ~3,3 USD a 480p o ~7,4 a 720p para las mismas 4 llamadas, a cambio de menos calidad.
- **Prompts:** cada llamada sale de `prompts_video.md` (marcas, un segundo antes, cámara del gris, voces nativas, AUDIO LOCK), adaptado a cómo nombra cada modelo sus referencias:
  - Seedance: `@Image1`, `@Video1`.
  - H3 Max: `Image 1`, `Video 1`, con `prompt_expansion_mode: "disabled"` para que fal no reescriba la dirección.
  - Kling web: el texto tal cual, con el MP4 del gris de referencia.
