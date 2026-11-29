# Revisión del render v1 · ruta mixta en fal (29-nov)

Se corrieron 14 llamadas con el OK de Cristián: 10 en H3 Max a 480p (incluida c05a para comparar) y 4 en Seedance 2.5 draft a 480p. Las 4 llamadas de Kling web siguen pendientes. Todas terminaron sin error y todas traen audio nativo.

La revisión es por hojas (gris arriba, render abajo, en el medio de cada plano) y por el corte armado. **El audio no lo escuché**: solo medí que no esté mudo (volumen medio entre −20 y −36 dB). La única línea con diálogo en fal es la de Hugo en c04b.

## Costo real

| Modelo | Llamadas | Costo |
|---|---:|---:|
| H3 Max 480p | 10 | **5,03 USD** = 2,02 por segundos + 3,01 por tokens de referencia |
| Seedance 2.5 draft | 4 | **~6,33 USD** (estimado con la tarifa publicada; verificar en el panel de fal) |
| **Total** | 14 | **~11,4 USD** (estimado antes: ~8,4) |

- **Por qué subió:** H3 Max cobra 0,02 USD por cada 1.000 tokens de referencia sobre 4.096. Cada llamada usó entre 8.328 y 27.198 tokens (el resultado los informa en `reference_tokens`), y eso duplicó el costo de H3.
- **Cómo bajarlo:** mandar menos hojas a H3, sacando las imágenes de luz (F0x) cuando el gris ya da el encuadre. Cada imagen agrega cerca de 1.800 tokens (≈0,04 USD), así que sacar dos ahorra ~0,07 USD por llamada.

## Toma por toma

| Llamada | Modelo | Veredicto | Qué salió bien | Qué falló |
|---|---|---|---|---|
| c00a | H3 | **Sirve** | Martina de perfil con la mirada; la mano y la bota empujan el maletín | b0_p1 sale más abierto que el primerísimo plano del gris |
| c00b | H3 | **Sirve** | La pareja dormida, la cabeza contra el vidrio; Martina se va sin mirar atrás | — |
| c01 | H3 | **Repetir b1_p2** | b1_p1: espalda contra la puerta, ojos cerrados, se aprieta la muñeca derecha | En b1_p2 se cuela el cuarto de concreto con la pantalla: mezcló los dos lugares de la llamada |
| c01f | H3 | **Ajustar** | Las muñecas con cinta gris, igual al plano anterior; el cuarto, la silla y la luz cenital | En b1_f2 el maletín queda en el suelo, no en las rodillas, y la figura enmascarada casi no se ve |
| c03a | H3 | **Repetir b3_p3** | Los cierres saltan solos; la niebla sube entre los zapatos | En b3_p3 la luz cambia a blanca y fría, de tren moderno: se rompe la continuidad ámbar |
| c03b | Seedance | **Sirve, con reservas** | La cabeza gira; el salto con movimiento; la lectora grita, el libro cae y hay niebla en el piso | La esposa aparece leyendo un libro (se confunde con la lectora). Falta verificar que los ojos se pongan blancos |
| c04a | H3 | **Sirve** | La ola de cabezas, Iván se para; la mano de Martina en el brazo de Tomás; entra la luz roja | — |
| c04b | Seedance | **Sirve** | Las siluetas golpean la ventanita; Hugo con la llave en alto; la estampida, con Tomás arrastrando a Martina | b4_p4 sale con luz ámbar/azul en vez de roja (va después del apagón). Falta escuchar la voz de Hugo |
| c05a | Seedance | **Sirve** | La llave forzada; el grupo hacia la cámara; el brazo atraviesa el vidrio y agarra a Carmen | En b5_p1 se ve la cara de Hugo, y la ficha pedía solo manos y hombro |
| c05a | H3 (comparación) | No se usa | b5_p1 con solo manos, más fiel a la ficha | En b5_p2 el grupo camina de espaldas: dirección invertida respecto del gris |
| c05b | H3 | **Sirve** | La palma de Carmen en el vidrio, Iván la arranca; la llave gira; entran en tropel | En b5_p7 no se ve a Iván |
| c05i | H3 | **Sirve, verificar** | La palma con el corte y la mancha, con el vidrio roto y la luz roja | Verificar que la mano y la manga sean de Carmen |
| c06a | Seedance | **Sirve** (la mejor) | Hugo aplasta la mano y cierra con llave; la cara contra el vidrio; el plano general con el grupo | — |
| c06b | H3 | **Repetir b6_p3** | b6_p2: Carmen esconde el puño en el abrigo | En b6_p3 aparece Carmen en vez de Martina y caminan en vez de estar sentados |

## Lo que aprendí para los prompts

1. **El reparto por llamada confunde al modelo.** El CAST LOCK junta a todos los de la llamada y el modelo pone a cualquiera en cualquier plano (por ejemplo Carmen en b6_p3). Arreglo: una línea `IN FRAME:` por plano, con solo quienes están en ese plano.
2. **Dos lugares en una llamada se mezclan** (c01). Arreglo: el set y la luz por plano, no por llamada; o separar los planos del tren de los del cuarto.
3. **La luz se desvía en el último plano** (c03a). Arreglo: repetir la línea de luz dentro de cada plano.
4. **Seedance sigue mejor la dirección del gris en acción** (c05a: personas hacia la cámara). H3 sirve para planos tranquilos y es más barato.

## Lo que falta

- Escuchar el audio nativo, sobre todo a Hugo en c04b: acento y que no hable nadie más.
- Repetir en H3 con los arreglos: c01 (b1_p2), c01f, c03a (b3_p3) y c06b (b6_p3). Unos ~1,8 USD a la tarifa medida, menos si se sacan las imágenes de luz.
- Las 4 llamadas de diálogo en Kling web.
- Los drafts de Seedance se pueden completar a 1080p con su `draft_id` hasta el 13-dic-2026. El precio de completar no está publicado. Los id están guardados en la carpeta de trabajo, no en git.
