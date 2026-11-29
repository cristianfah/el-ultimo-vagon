# Prueba barata del cap. 1 (gris en Blockout)

**Estado: concluida el 29-nov-2026, esperando el feedback de Cristián. Para retomar, leer primero [`ESTADO_Y_TRASPASO.md`](ESTADO_Y_TRASPASO.md).**

Prueba aparte del piloto. Rama `claude/prueba-barata-cap01`, sin mergear. El piloto en Blender sigue en `claude/piloto-cap01` y no se tocó.

El guion es `guion/cap01/cap01_v10.md` tal cual: mismas líneas y mismo orden de beats. La puesta en escena es nueva y se puede regenerar entera con un script.

| Archivo | Qué es |
|---|---|
| `tabla_cambios.md` | Por plano: cámara, qué cambié respecto de la v10 y por qué |
| `prompts_video.md` | Un prompt de video por plano, en inglés, con la línea de los cilindros, voces nativas y AUDIO LOCK |
| `notas_guion_cap01.md` | Dónde me estorbó el guion, una línea por nota, ordenadas por impacto |
| `propuesta_render.md` | Llamadas, costo por plano y la prueba de 4 s (Kling 720p y Seedance 480p draft) |
| `revision_render_v1.md` | Revisión del render v1 en fal: costo real, veredicto por toma y lo aprendido para los prompts |
| `BITACORA.md` | Decisiones e instrucciones, en orden |
| `prompts_llamadas.md` · `llamadas.json` | Ruta mixta: un prompt por llamada (varios planos con cortes) con la sintaxis de cada modelo, costo y referencias |
| `fichas.json` | Datos de las fichas (para las páginas de storyboard) |
| `blockout/build_cap01.py` | Arma la escena: el set fijo (vagón 2, vagón 5, fuelle, último vagón, cuarto del rapto), los cilindros con nariz y una cámara por plano |
| `blockout/fichas.py` | Escribe la tabla, los prompts y `fichas.json` |
| `blockout/montar_render.py` | Arma el corte del capítulo plano por plano desde las tomas (gris donde falta) |
| `blockout/llamadas.py` | Agrupa los planos en llamadas, escribe los prompts por modelo y corta el gris de cada llamada (con 1 s de pre-roll) |
| `blockout/hojas_contacto.py`, `blockout/storyboard_paginas.py` | Hojas de contacto y páginas de storyboard por bloque |
| `blockout/planos.json` | Inicio y duración de cada plano |

Los binarios (animatic, páginas de storyboard, MP4 por plano) van al Drive, no a git.

## Cómo se regenera

```bash
python3 -I blockout/build_cap01.py /tmp/ops.json blockout/planos.json
canvas new && canvas ops /tmp/ops.json
python3 -I blockout/fichas.py blockout/planos.json .
python3 -I blockout/llamadas.py blockout/planos.json <planos_mp4/> <salida_mp4/> . <ffmpeg>
```

Para exportar: `canvas export --shot <id>` plano por plano, y unirlos con ffmpeg. **`canvas export` del timeline completo salió roto** (desde el plano 15 repite el mismo cuadro); por plano sale bien.
