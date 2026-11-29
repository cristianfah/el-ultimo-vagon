# Estado y traspaso · prueba barata del cap. 1

**Estado (29-nov-2026): CONCLUIDA. Hay que esperar el feedback de Cristián.** No sigas con nada pagado ni con repeticiones hasta que él lo pida.

Este documento es para que otro agente, en otra sesión, retome con todo el contexto. Léelo entero antes de tocar algo.

---

## 1. Qué fue esta prueba

- **Objetivo:** el cap. 1 completo de «El Último Vagón» (microserie vertical de terror) en una versión barata. Primero el gris en **Blockout**, y después un render mixto de bajo costo.
- **Origen:** pedido de Cristián del 29-nov, aparte del piloto.
- **Rama:** `claude/prueba-barata-cap01` en `github.com/cristianfah/el-ultimo-vagon`. Sin merge, sin PR, sin force-push.
- **El piloto en Blender** sigue en `claude/piloto-cap01` y no se tocó.
- **El guion es `guion/cap01/cap01_v10.md` tal cual.** La puesta en escena es mía y debe pasar la checklist de 6 reglas del documento 07 (en el Drive: `07_retomar_piloto_cap01_2026-11-17.md`), con las marcas del guionista ([R] respiración, [D] dirección en cuadro, [T] tarea física, [E] emoción, [S] sonido). Duración de cada plano = acción + 0,5 s.

### Commits de la rama, en orden

| Commit | Qué tiene |
|---|---|
| `d29e18c` | El gris en Blockout, la tabla de cambios, los prompts por plano y las notas de guion |
| `c032e3a` | La propuesta de render con el saldo real de Kling |
| `aed279d` | Los prompts por llamada para la ruta mixta; cámara fija o en mano explícita |
| `0eb8197` | Render v1 en fal, la revisión por toma y el corte del capítulo |
| (este) | El traspaso y el paquete en el Drive |

## 2. Reglas de Cristián (siguen vigentes)

- **Gasto:** cero generaciones pagadas sin su OK explícito, por cada tanda. Antes de pedirlo, dar el costo por llamada.
- **Claves:** solo de variables de entorno (`FAL_KEY`, `ELEVENLABS_API_KEY`). Nunca imprimirlas, escribirlas en archivos o logs, ni ponerlas en commits o prompts.
  - En esta sesión `FAL_KEY` **no estaba** en el entorno: fal se usó por su MCP.
  - Kling va por su MCP.
- **Git:** solo texto. Los PNG, MP4, .blend y zips van al Drive del proyecto.
- **Nada público:** no publicar, no nombrar el proyecto en público, no compartir fuera del Drive del proyecto.
- **No inventar** parámetros, endpoints ni precios. Si algo no está verificado, decirlo.
- **Herramientas:** no mezclar Blockout con Blender. Si Blockout traba, avisar antes de volver a Blender.
- **Voces:** las **nativas del modelo**, no ElevenLabs. En los prompts van con el AUDIO LOCK sacado de `produccion/voces.md`: acento santiaguino suave, nunca mexicano, neutro ni de España, y quien no habla tiene la boca cerrada.
- **Prompts:** a los modelos van en inglés y el diálogo en español.
- **Con Cristián:** español chileno, corto y claro, y siempre un solo siguiente paso.

## 3. Dónde está todo

### En git (esta carpeta)

| Archivo | Para qué |
|---|---|
| `README.md` | Índice y cómo regenerar |
| `BITACORA.md` | Decisiones en orden cronológico |
| `tabla_cambios.md` | Plano por plano: qué cambié frente a la v10 y por qué (25 cambiados, 18 iguales) |
| `prompts_video.md` | Prompt por plano (43) |
| `prompts_llamadas.md` / `llamadas.json` | Prompt por llamada (18) con la sintaxis de cada modelo, el costo y las referencias |
| `notas_guion_cap01.md` | 10 notas de guion ordenadas por impacto (para el guionista) |
| `propuesta_render.md` | Agrupación de las 17 llamadas, costos y la ruta mixta |
| `revision_render_v1.md` | **Resultado del render v1**: costo real, veredicto por toma y lo aprendido |
| `blockout/build_cap01.py` | Arma la escena en Blockout: set fijo, cilindros con nariz, 43 cámaras |
| `blockout/fichas.py` | Fichas por plano → tabla, prompts por plano y `fichas.json` |
| `blockout/llamadas.py` | Agrupa los planos en llamadas, escribe los prompts por modelo y corta el gris de cada llamada con 1 s de pre-roll |
| `blockout/montar_render.py` | Arma el corte del capítulo plano por plano desde las tomas (gris donde falta) |
| `blockout/hojas_contacto.py`, `blockout/storyboard_paginas.py` | Hojas de contacto y storyboard |
| `blockout/planos.json` | Inicio y duración de los 43 planos (71,5 s) |

### En el Drive del proyecto

Carpeta **`prueba_barata_cap01 · render v1 2026-11-29`** (id `1mfae0QtjQlOK3ATG75q8C7tlx4Ye3SVH`), dentro de la carpeta del proyecto (`15r7vIdVliV0BZuFz8Lm13amwKVpM8z3s`):

| Archivo | Qué es |
|---|---|
| `corte_v1_liviano.mp4` | El corte del capítulo (71,5 s, 480×854), comprimido. Cada plano lleva su etiqueta y hay gris donde falta Kling |
| `originales_1.zip` … `originales_6.zip` | Las 14 tomas de fal **en calidad original** |
| `tomas_render_v1_1.zip`, `_2.zip` | Las mismas 14 tomas comprimidas, para revisar rápido |
| `cap01_gris_v1.mp4`, `cap01_gris_v1_qa.mp4` | El animatic gris (el `_qa` lleva id de plano, tiempo y diálogos) |
| `grises_por_llamada.zip` | El gris cortado por llamada, con pre-roll: es el `Video 1` que se manda a los modelos |
| `hojas_revision_render_v1.zip` | Hojas de revisión por llamada (gris arriba, render abajo) |
| `storyboard_1.zip`, `storyboard_2.zip` | Páginas de storyboard por bloque |
| `estado_fal_render_v1.json` | Por toma: endpoint, `request_id`, `submission_key`, URL del original en fal, `reference_tokens` y `draft_id` de Seedance. Además, las URL de fal de las 20 hojas de referencia subidas |

**La carpeta de trabajo local de esta sesión se borra con la sesión.** Lo que importa está en git o en el Drive.

- **Hojas de personaje y de set:** salen del Drive del proyecto (carpeta `imagenes` y el kit). Sus copias en fal están en `estado_fal_render_v1.json`, pero esas URL pueden vencer.
- **Los `draft_id` de Seedance** están solo en el Drive (no en git) y sirven hasta el **13-dic-2026**.

## 4. Herramientas (cómo está armado este Mac)

- **Node v26.13.1** está en `~/.local/node`, con enlaces en `~/.local/bin`. Se instaló con OK de Cristián.
- **Blockout:** plugin `blockout@blockout` (scope usuario).
  - Se maneja con la CLI `canvas` (acceso en `~/.local/bin/canvas`, que llama a `~/.claude/plugins/cache/blockout/blockout/e5e9f555c7d8/bin/canvas.mjs`).
  - Lienzo en `http://127.0.0.1:5317`. Exportar, sacar snapshots y armar el storyboard necesita una pestaña abierta.
  - **`canvas export` del timeline completo sale roto**: desde el plano 15 repite un cuadro. Hay que exportar plano por plano (`canvas export --shot <id>`) y unir con ffmpeg.
  - Los exports por plano traen **un cuadro menos**; `montar_render.py` lo rellena con `tpad`.
- **ffmpeg 7.1** viene dentro de `imageio_ffmpeg`, sin `ffprobe`: `python3 -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())"`.
- **Blender** está en `~/Applications`, pero no se usa en esta prueba.
- **Python:** PIL e imageio_ffmpeg están en el site de usuario. Por eso los scripts que los usan van con `python3 -E`, no con `-I`.
- **Regenerar todo:** ver `README.md`. El orden es `build_cap01.py` → `canvas ops` → exportar por plano → `fichas.py` → `llamadas.py` → (render) → `montar_render.py`.

## 5. Modelos y costos (medidos o leídos el 29-nov)

| Modelo | Endpoint | Cómo cobra | Medido en esta prueba |
|---|---|---|---|
| **H3 Max** (fal) | `minimax/h3-max/reference-to-video` | 0,05 USD/s a 480p · 0,08 a 768p · 0,16 a 1080p, **más 0,02 USD por cada 1.000 tokens de referencia sobre 4.096** | 8.300–27.200 tokens por llamada: cada hoja ≈1.800 tokens y el video ≈2.400 tokens por segundo. **Los tokens duplicaron el costo.** 10 llamadas = 5,03 USD |
| **Seedance 2.5** (fal) | `bytedance/seedance-2.5/us/reference-to-video` | Por tokens; con video de referencia se cobra **entrada + salida** (≈0,264 USD por segundo de salida en 480p/draft) | 4 llamadas ≈6,33 USD (**estimado; confirmar en el panel de fal**) |
| **Kling 4.0** | MCP `omni_ref_video` o web | 12 créditos/s con video de referencia (medido por el MCP el 10-nov) | No se usó en esta prueba |

### Detalles por modelo

- **H3 Max:** se usó `prompt_expansion_mode: "disabled"` para que fal no reescriba la dirección. En el prompt las referencias se nombran `Image N` y `Video 1`. El video de referencia dura entre 2 y 15 s; la toma sale hasta 0,7 s más larga de lo pedido.
- **Seedance 2.5:** con `draft: true` sale a 480p y devuelve un `draft_id`, que se puede completar a 1080p o 4K en 14 días con la misma cuenta (el precio de completar no está publicado). Dura como mínimo 4 s, en segundos enteros. Las referencias se nombran `@Image1` y `@Video1`.
- **Kling, saldo:** la web muestra 3.242 créditos (0 de plan + 176 de recarga + 3.066 de bonificación). **El MCP solo ve los 176 de recarga.** Los de bonificación sirven solo en la web y la app, y 3.000 de ellos vencen el **18-dic-2026**.
- **Kling, límites:** dura de 3 a 30 s en enteros y acepta hasta 10 imágenes.
- **Gasto de esta prueba:** ~11,4 USD en fal. Kling: 0.

## 6. Resultado del render v1 (resumen; el detalle está en `revision_render_v1.md`)

| Estado | Llamadas |
|---|---|
| **Sirven** | c00a, c00b, c04a, c04b, c05a (Seedance), c05b, c06a (la mejor) |
| **Sirven con reservas** | c03b: la esposa lee un libro; falta ver los ojos blancos. c05i: confirmar que la mano sea de Carmen |
| **Repetir** | c01: el cuarto de concreto se cuela en b1_p2. c01f: el maletín no queda en las rodillas. c03a: la luz cambia a blanca en b3_p3. c06b: Carmen en vez de Martina en b6_p3 |
| **Comparación** | c05a en H3: el grupo camina al revés del gris. Seedance sigue mejor la acción; H3 sirve para los planos tranquilos |
| **Pendiente** | c02a, c02b, c07a y c07b, las de diálogo, en Kling web. Sus prompts están listos en `prompts_llamadas.md` |
| **Fuera del render** | b1_f3: la pantalla con «VAGÓN 2», que es imagen aprobada más texto en post |

**El audio nativo no se escuchó.** Solo se verificó que no esté mudo. La única línea de diálogo generada en fal es la de Hugo en c04b.

## 7. Lo aprendido para los prompts (aplicar antes de la próxima tanda)

1. **Reparto por plano, no por llamada.** Agregar una línea `IN FRAME:` con solo quienes están en ese plano. El CAST LOCK de toda la llamada hace que el modelo cambie personas entre planos.
2. **Set y luz dentro de cada plano.** Si una llamada mezcla dos lugares (tren y cuarto), el modelo los funde. Separarlos o repetir set y luz por plano.
3. **Menos imágenes en H3.** Cada hoja cuesta ≈0,04 USD en tokens. Sacar las de luz (F0x) cuando el gris ya da el encuadre.
4. **El pre-roll de 1 s funciona** (la regla de un segundo antes del 07): las tomas arrancan con movimiento y ese segundo se corta en el montaje.

Estos cambios **no están hechos todavía** en `blockout/llamadas.py`.

## 8. Pendientes, en orden (todos esperan a Cristián)

1. **Su feedback.** Dijo que tiene comentarios: escucharlos antes de cualquier otra cosa.
2. Escuchar el audio nativo, sobre todo a Hugo en c04b: acento chileno y que no hable nadie más.
3. Aplicar los arreglos de la sección 7 en `llamadas.py`, regenerar y pedir OK para repetir c01, c01f, c03a y c06b en H3 (~1,8 USD a la tarifa medida, menos si se sacan hojas).
4. Las 4 llamadas de diálogo en Kling web (~360 créditos de bonificación, que vencen el 18-dic). Las sube Cristián, o un agente en su Chrome con su OK por cada envío.
5. Decidir si se completan los drafts de Seedance a 1080p antes del 13-dic. Primero ver el precio.
6. Las notas de guion (`notas_guion_cap01.md`) son para el guionista: la v10 no se cambió.
