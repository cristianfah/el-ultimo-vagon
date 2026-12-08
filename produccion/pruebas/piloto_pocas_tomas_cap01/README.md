# Piloto de pocas tomas · cap. 1 (8-dic-2026)

Prueba aparte del piloto (`claude/piloto-cap01`) y de la prueba barata (`claude/prueba-barata-cap01`); no toca esas ramas.

**Pregunta:** ¿sale una pieza de buena calidad del cap. 1 con muy pocas generaciones largas (hasta ~45 s), cargando muchas referencias de imagen y el gris como video de referencia?

- Guion: `guion/cap01/cap01_v10.md` tal cual (mismas líneas, mismo orden).
- Gris y planos: los de `claude/prueba-barata-cap01` (`produccion/prueba_barata_cap01/blockout/planos.json`, 43 planos, 71,5 s). No se arma otro.
- Binarios: Drive, carpeta `piloto_pocas_tomas_cap01 · 2026-12-08` (id `1Tw-oTRV_P8o8rWhjWmDvRAaVlcaz6CE9`). En git solo texto.

| Archivo | Qué tiene |
|---|---|
| `verificacion_modelos.md` | Paso 0: HappyWan, Nano Banana 3 y Seedream 5.5 (endpoint, límites, precio, fuente) |
| `plan_tomas.md` | Agrupación de los 43 planos en 3 llamadas, costo por llamada y la toma de prueba |
| `reglas_direccion.md` | Las 24 reglas de sirlifehacker adaptadas al cap. 1, con la línea para el prompt |
| `prompts_tanda2.md` | Prompts completos y referencias de las 9 llamadas de la tanda 2 (hojas v2 y sets) |
| `prompt_T2.md` | Prompt completo, parámetros y referencias de la toma de prueba T2 (HappyWan) |
| `LOG.md` | Cada generación: modelo, parámetros, prompt, referencias, costo, veredicto |
