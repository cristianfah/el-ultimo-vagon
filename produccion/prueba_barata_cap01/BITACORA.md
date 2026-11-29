# Bitácora · prueba barata del cap. 1

### 2026-11-29 · instrucción de Cristián
- Prueba aparte del piloto: el cap. 1 completo en gris, con Blockout; rama nueva `claude/prueba-barata-cap01`; guion v10 tal cual; la puesta en escena la repienso yo y debe pasar la checklist de 6 reglas del 07 con las marcas del guionista; duración = acción + 0,5 s.
- Personajes: cilindros con el color de cada uno (#rrggbb) y un cono de nariz. Set fijo una vez, en 9:16, una cámara por plano. No mezclar con Blender.
- Entregables: animatic gris (MP4 9:16) y storyboard; tabla de cambios; un prompt por plano con la línea de los cilindros; `notas_guion_cap01.md`. Cero generaciones pagadas sin su OK.
- Agregado después: **voces nativas del modelo, no las de ElevenLabs**, y **una prueba también en Seedance 480p draft**.

### 2026-11-29 · instalación
- Este Mac no tenía Node (Blockout pide 20 o más). Con OK de Cristián: Node v26.13.1 LTS de nodejs.org (29 MB), hash verificado contra el oficial, instalado en `~/.local/node` sin administrador.
- Plugin `blockout@blockout` instalado (scope usuario). Revisado antes: MIT, dos hooks (`Stop`, `UserPromptSubmit`) que no hacen nada si el lienzo no corre.
- `/blockout:start` no carga en esta sesión porque empezó antes de instalar el plugin. Se maneja el lienzo con su CLI `canvas` (acceso corto en `~/.local/bin/canvas`). El chat del lienzo necesita una sesión nueva.

### 2026-11-29 · reglas de dirección
- La página de @sirlifehacker arma las tarjetas con JavaScript; las 24 reglas se sacaron del código de la página. Se usan las 6 del 07.

### 2026-11-29 · el gris
- Set: vagón 2 (x = 12) y vagón 5 (x = 0) con el mismo módulo (asientos 2+2, pasillo de 0,6 m, ventanas como huecos, puertas con ventanita), fuelle de 2,5 m, último vagón con una sola puerta y la cabina al fondo a la izquierda, y el cuarto del rapto. El capítulo es una sola acción continua de 71,5 s; cada plano la mira desde su cámara.
- Primera vuelta: los planos cerrados se llenaban con el color de un cilindro (cámara a 0,3–0,8 m). Se rehízo cada cámara con la distancia que da el ancho de cuadro pedido: distancia = ancho × lente / 20,25 mm (en 9:16 el ancho del sensor full frame es 20,25 mm).
- Otros arreglos: asientos con hueco abajo (para ver el maletín), sin vidrio opaco en las ventanitas (tapaba a Diego y a los infectados), Diego en otro color (se confundía con Martina), Iván y Hugo fuera de los ejes de los planos tomados desde la puerta.
- **Exportación:** `canvas export` del capítulo entero salió roto (repetía un cuadro desde el plano 15). Se exportó plano por plano y se unió con ffmpeg: 71,5 s, 1.716 cuadros, verificado en cinco tiempos.
- Resultado: 43 planos; 25 con cambios de puesta en escena y 18 iguales a la v10 porque ya pasaban la checklist.

### 2026-11-29 · saldo de Kling (corregido)
- Primero escribí que Kling tenía solo 176 créditos: era lo que daba el MCP. **Error mío: Cristián mostró la web con 3.242** (0 de plan + 176 de recarga + 3.066 de bonificación; 3.000 de esos vencen el 18-dic-2026).
- El MCP sigue viendo 176: los de bonificación sirven solo en la web y la app de Kling. Propuesta corregida en `propuesta_render.md`.
- Gasto de esta prueba: **0 créditos, 0 USD**.

### 2026-11-29 · ruta mixta y prompts por llamada
- Cristián eligió la ruta mixta: **H3 Max** (fal, 480p) para las llamadas simples, **Seedance 2.5 draft 480p** para las de más detalle y movimiento (c03b, c04b, c05a, c06a), **Kling 4.0 en la web** con los créditos de bonificación para las de diálogo (c02a, c02b, c07a, c07b), y c05a también en H3 Max para comparar.
- `blockout/llamadas.py` arma un prompt por llamada desde las mismas fichas: los planos van en orden, con sus tiempos y un HARD CUT donde corta el gris; las voces nativas llevan su AUDIO LOCK, la línea de los cilindros y los diálogos van con el tiempo dentro de la llamada. Las referencias se nombran según el modelo: `@Image1`/`@Video1` en Seedance; `Image 1`/`Video 1` en H3 Max (con `prompt_expansion_mode: disabled`) y en Kling.
- **Un segundo antes** (regla del 07): cada llamada parte con 1 s de pre-roll, con la vida ya andando en el encuadre del primer plano; en el gris es el primer cuadro congelado, y en el montaje se corta.
- Checklist del prompter: cada cámara dice fija o en mano; los planos fijos llevan «No push-in, no drift». Se completaron 6 planos que no lo decían (b0_p3, b3_p2, b3_p5, b4_p4, b5_p5, b7_p2) y se regeneró `prompts_video.md`.
- Cada llamada lleva la hoja de identidad de cada personaje con nombre que aparece en ella, aunque la ficha del plano no la pidiera (por ejemplo, Martina y Tomás en c05a).
- Costo estimado: ~8,4 USD en fal (H3 Max ~2,1 más el extra no publicado de tokens del video de referencia; Seedance draft ~6,3) + 360 créditos de Kling web. Nada generado todavía.

### 2026-11-29 · render v1 en fal (con OK de Cristián: «Sí, corre fal»)
- Se subieron a fal 20 hojas de referencia y 14 grises por llamada. Se corrieron 14 llamadas: 10 en H3 Max 480p (incluida c05a para comparar) y 4 en Seedance 2.5 draft. Todas terminaron, todas con audio nativo. Los MP4 están en la carpeta de trabajo (`render_v1/`), no en git.
- **Costo:** ~11,4 USD (H3 5,03 medido con `reference_tokens`; Seedance ~6,33 estimado). Antes había estimado ~8,4 USD: no conté los tokens de referencia de H3, que costaron 3,01 USD.
- `blockout/montar_render.py` arma el primer corte del capítulo plano por plano (71,5 s, 1.716 cuadros), con el gris donde falta Kling y en b1_f3. Corregido un cuadro que faltaba por plano: los grises por plano traen un cuadro menos.
- Revisión en `revision_render_v1.md`: 9 llamadas sirven y 4 hay que repetir o ajustar (c01, c01f, c03a, c06b). El audio todavía no se escucha.

### 2026-11-29 · cierre
- Cristián da la prueba por concluida: «deja la prueba como concluida, documenta todo, seguimos en otro momento tengo feedback que dar».
- Binarios al Drive, en la carpeta `prueba_barata_cap01 · render v1 2026-11-29` (16 archivos):
  - el corte comprimido;
  - las 14 tomas originales en 6 zips de menos de 7 MB, y además comprimidas;
  - el animatic gris y su versión QA;
  - los grises por llamada, las hojas de revisión y el storyboard;
  - `estado_fal_render_v1.json`, con los request_id, los draft_id y las URL de fal.
- Traspaso para otro agente en `ESTADO_Y_TRASPASO.md`. No queda nada en curso ni pagado pendiente.
