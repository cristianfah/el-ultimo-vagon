#!/usr/bin/env python3
"""Fichas de la prueba barata del cap. 1: por plano, cámara, qué pasa, qué cambió frente a la v10 y por qué,
y los datos del prompt (en inglés). Escribe fichas.json, tabla_cambios.md y prompts_video.md.
Uso: python3 -I fichas.py <planos.json> <carpeta_salida>"""
import json, os, sys

LEYENDA = [("Martina", "#d4b98c"), ("Tomás", "#23366b"), ("Diego", "#9b9877"), ("Carmen", "#86b6d9"), ("Iván", "#5c3f2a"),
           ("Hugo", "#b0823c"), ("hombre camisa azul", "#1f5fd1"), ("esposa", "#efe6cf"), ("lectora", "#8a3a46"),
           ("joven", "#6f7d6a"), ("captor", "#9aa3aa"), ("pasajeros", "#7c7c7c"), ("infectados", "#262626")]
BLOQUES = {"b0": "El maletín", "b1": "El recuerdo", "b2": "El regreso", "b3": "El maletín se abre", "b4": "El grito",
           "b5": "La huida", "b6": "El encierro", "b7": "Diego"}
LAYOUT = {
 "b0": "Vagón 2: pasillo al centro, ventanas en los dos muros, frente hacia +z. La pareja en la fila del medio, lado izquierdo (él en la ventana, ella en el pasillo); el maletín bajo el asiento de él, por el lado del pasillo. La lectora más atrás, al otro lado del pasillo.",
 "b1": "Martina, de espaldas contra la puerta del fondo del vagón 2. Flashes: cuarto de concreto, una silla sin brazos al centro, la pantalla en el muro derecho.",
 "b2": "Vagón 5: Martina en la ventana (izquierda del cuadro visto de frente), Tomás en el pasillo (derecha). La ventana siempre del lado de Martina.",
 "b3": "Vagón 2, mismo set y mismas marcas del bloque 0. La lectora más atrás, al otro lado del pasillo, mirando hacia la pareja.",
 "b4": "Vagón 5: puerta delantera (infectados) al frente; puerta trasera (Hugo, hacia el fuelle) atrás. Iván y Carmen más adelante que Martina y Tomás.",
 "b5": "Fuelle angosto sin ventanas: la puerta del vagón 5 (con ventanita) de un lado y la del último vagón (cerradura y manija a la derecha vista desde el fuelle) del otro.",
 "b6": "Último vagón: una sola puerta (ventanita, tubo frío encima); asientos 2+2 mirando a la puerta; al fondo la ventana trasera negra y la cabina del revisor a la izquierda. Martina a la izquierda de Tomás mirando la puerta.",
 "b7": "Último vagón, mismas marcas del bloque 6. Desde el lado de la puerta: Martina a la derecha del cuadro, Tomás a la izquierda. Diego afuera, en el fuelle, detrás de la ventanita.",
}

# Fichas: camara (dirección, lente, altura, movimiento), pasa (2-3 líneas), cambio, motivo, y datos del prompt.
P = {}
def ficha(sid, camara, pasa, cambio, motivo, cast, action, cam_en, sound, dialogue=None, marks="", refs=()):
    P[sid] = dict(camara=camara, pasa=pasa, cambio=cambio, motivo=motivo, cast=cast, action=action, cam_en=cam_en,
                  sound=sound, dialogue=dialogue, marks=marks, refs=list(refs))

# --- Bloque 0
ficha("b0_p1", "Perfil desde el pasillo · 85 mm · ojos · mínima, respira", ["Primerísimo plano de perfil.", "Sus ojos recorren el pasillo y vuelven."],
      "Cámara a 1,9 m por el pasillo con 85 mm, en vez de a centímetros.", "Teleobjetivo comprime y aísla; a centímetros la cara se deforma y el cilindro no se lee.",
      ["MARTINA"], "Martina, standing in the aisle in profile, eyes travelling from one end of the aisle to the other and back; her breath stops when her eyes come back. GOAL: not be seen. TACTIC: move only the eyes.",
      "Extreme close-up in profile, 85mm, from down the aisle at eye height; handheld, barely breathing with her.", "Rail rhythm, rain on the windows, her held breath.",
      marks="[R] held breath, the chest stops when her eyes return. [D] profile; eyes to the end of the aisle and back.", refs=("HOJA_martina", "F08_v2_ambar_bajo"))
ficha("b0_p2", "A ras de piso desde el pasillo · 30 mm · fija", ["Su mano empuja el maletín bajo el asiento.", "Se traba en el riel; lo termina con la bota."],
      "La cámara mira bajo la fila desde atrás, con los pies de la pareja en cuadro.", "Que se vea de quién es el asiento sin otro plano: el maletín queda junto a los zapatos del hombre.",
      ["MARTINA (hand and boot only)", "the man in the blue shirt and his wife (feet only)"], "Her RIGHT hand (charcoal coat sleeve, oatmeal cuff over the knuckles) pushes the dark briefcase under the man's seat from the aisle side; it catches on the seat rail; the toe of her brown boot pushes it the rest of the way. The hand trembles. ONLY THE BRIEFCASE AND HER HAND MOVE.",
      "Floor-level insert from the aisle, 30mm, locked off; it only vibrates with the train.", "Leather scraping the rail; one short snore from above enters before the cut.",
      marks="[T] push, catch on the rail, boot finishes it; the hand trembles.", refs=("HOJA_martina", "PROP_maletin_v2", "HOJA_extra_pareja_camisa_azul"))
ficha("b0_p3", "De frente desde dos filas adelante · 35 mm · paneo corto a Martina", ["El hombre se remueve y ronca.", "Paneo corto hacia Martina, congelada."],
      "Cámara por encima del respaldo de adelante; el paneo espera el ronquido.", "El paneo nace del ronquido (motivo), no corre solo; el respaldo ensucia el cuadro.",
      ["the man in the blue shirt", "his wife", "MARTINA"], "The man, asleep against the window with his wife asleep on his shoulder, stirs, snores once and his head slides down the glass. Martina, standing in the aisle at the edge of frame, freezes with her hand on the seat back. GOAL: not be seen. TACTIC: become still.",
      "Medium shot over the seat back in front, 35mm, on a tripod (not handheld); holds on him; at 0.6s a short quick pan to her (because she is what we fear for), then holds.", "The short snore; rail rhythm.",
      marks="[T] Martina's hand grips the seat back.", refs=("HOJA_martina", "HOJA_extra_pareja_camisa_azul", "F08_v2_ambar_bajo"))
ficha("b0_p4", "Desde la altura del asiento hacia la cola · 28 mm · fija", ["Martina se aleja sin mirar atrás.", "La lectora da vuelta una página al fondo."],
      "Igual a la v10.", "Ya cumple: el secreto queda quieto en primer término y el único movimiento del fondo es la página.",
      ["MARTINA (from behind)", "the woman reading", "sleeping passengers"], "Martina walks away fast toward the rear door, never looking back. In the soft foreground, the metal corner of the briefcase under the seat. Far back across the aisle, the woman reading turns one page and does not look at Martina.",
      "Wide down the aisle from seat height, 28mm, locked off.", "Her steps; a low hum enters in the last 0.3s (the flash).",
      marks="[T] the woman far back turns one page: the only movement in the background. [S] low hum at the end.", refs=("HOJA_martina", "PROP_maletin_v2", "F08_v2_ambar_bajo"))
# --- Bloque 1
ficha("b1_p1", "De frente, 1,7 m · 50 mm · fija", ["Contra la puerta, cierra los ojos.", "Se aprieta la muñeca derecha."],
      "Más lejos y con 50 mm: entran cara y muñecas.", "El corte por coincidencia necesita las muñecas en el tercio inferior del cuadro.",
      ["MARTINA"], "Martina leans her back against the rear door, exhales as she closes her eyes and grips her RIGHT wrist with her LEFT hand in front of her waist. Both wrists sit in the lower third of the frame.",
      "Close shot, 50mm, locked off, at chest height.", "The tape screech of the next shot starts on the last frame.",
      marks="[R] exhales as she closes her eyes. [T] grips the right wrist with the left hand.", refs=("HOJA_martina", "F08_v2_ambar_bajo"))
ficha("b1_f1", "Mismo lugar del cuadro · 50 mm · fija", ["Las muñecas amarradas con cinta sobre los muslos.", "Tira y la cinta no cede."],
      "Igual a la v10.", "Ya es un corte por coincidencia limpio.",
      ["MARTINA (wrists and thighs)"], "Her wrists, taped together with grey tape on her thighs, in exactly the same place of the frame as the previous shot; she pulls and the tape does not give. Chair without armrests.",
      "Close shot, 50mm, locked off.", "Tape screech; the train sound cuts to a dry low hum.", marks="[T] pulls against the tape.", refs=("HOJA_martina", "cuarto_rapto_martina_v2"))
ficha("b1_f2", "Picado sobre el hombro izquierdo del captor · 32 mm", ["La figura enmascarada deja el maletín en sus rodillas."],
      "Picado desde detrás del captor.", "El picado la achica frente a quien la obliga; se entiende el poder sin explicarlo.",
      ["MARTINA (seated)", "a masked figure"], "A figure in a smooth grey featureless mask leans in and places the briefcase on her knees. She does not move.",
      "High angle over the figure's shoulder, 32mm, locked off.", "Dry low hum.", refs=("HOJA_martina", "cuarto_rapto_martina_v2", "PROP_maletin_v2"))
ficha("b1_f3", "La pantalla llena el cuadro · 40 mm · empuje leve", ["Foto de Tomás en un andén.", "Único texto «VAGÓN 2», grande, en post."],
      "En el gris es un plano más; en el capítulo, imagen fija.", "No se genera: es la imagen aprobada con un empuje leve y el texto en post.",
      [], "Still image (PANTALLA_tomas_anden) filling the frame with a slow push; the only text, «VAGÓN 2», large, is added in the edit.",
      "Slow push in post.", "Dry low hum.", refs=("PANTALLA_tomas_anden",))
ficha("b1_p2", "Mismo encuadre que b1_p1 · 50 mm · fija", ["Abre los ojos, se estira la manga.", "Empuja la puerta."],
      "Igual a la v10.", "El mismo encuadre cierra el recuerdo.",
      ["MARTINA"], "Martina opens her eyes, lets go of her wrist, pulls the sleeve over it and turns to push the door open.",
      "Close shot, 50mm, locked off, same framing as b1_p1.", "The rattle returns one frame before she opens her eyes.",
      marks="[T] lets go, pulls the sleeve down, pushes the door. [S] rattle returns a frame early.", refs=("HOJA_martina", "F08_v2_ambar_bajo"))
# --- Bloque 2
ficha("b2_p1", "De frente sobre el respaldo de adelante · 28 mm · en mano muy suave", ["Ella se deja caer; él pregunta.", "«En el baño», sin mirarlo."],
      "Por encima del respaldo: de la cintura hacia arriba en vez de las rodillas.", "Desde el asiento de enfrente el respaldo tapa las rodillas; usarlo como primer término ensucia el cuadro.",
      ["MARTINA", "TOMÁS"], "Martina drops into the window seat (frame left) beside Tomás (frame right, aisle). TOMÁS — GOAL: know where she was. TACTIC: ask lightly. He lowers the phone he was holding when he sees her. MARTINA — GOAL: end the question. TACTIC: busy hands, straightening her open coat, never looking at him.",
      "Frontal two-shot over the seat back in front, 28mm, handheld very soft.", "Rail rhythm and rain.",
      dialogue=[("TOMÁS", 0.3, "¿Dónde estabas?", "curious, a trace of suspicion"), ("MARTINA", 2.0, "En el baño.", "too casual, too quick")],
      marks="[D] Martina frame left (window), Tomás frame right (aisle). [T] he lowers the phone; she straightens the coat. [R] Martina's short inhale before «En el baño».", refs=("HOJA_martina", "HOJA_tomas", "F09_ambar_asiento_pareja"))
ficha("b2_p2", "Inserto del regazo · 50 mm · fija", ["Se le ve la marca roja; baja la manga de un tirón."],
      "Igual a la v10.", "Es la pista que paga el bloque 1.",
      ["MARTINA (hands only)"], "Her coat sleeve has ridden up and shows a thin red line around her RIGHT wrist; the fingers of her LEFT hand pull the oatmeal cuff down over it in one tug. ONLY HER HANDS MOVE.",
      "Insert of her lap, 50mm, locked off.", "Rustle of the sleeve.", marks="[T] pulls the sleeve down in one tug.", refs=("HOJA_martina",))
ficha("b2_p3", "Sobre el hombro de ella · 50 mm · se acerca solo mientras pregunta", ["Tomás a la derecha, mirando a la izquierda.", "Pregunta por el papá."],
      "El acercamiento empieza con la pregunta y para cuando termina.", "Regla del motivo: la cámara se mueve porque la pregunta es la que le cuesta.",
      ["TOMÁS", "MARTINA (soft shoulder, frame left edge)"], "Tomás, frame right, looks frame left at Martina; behind him, the aisle and the seats across, never the window. Half smile: he decides not to push. TOMÁS — GOAL: feel the trip is for them. TACTIC: change the subject gently.",
      "Close shot over her soft shoulder, 50mm, handheld; a slow short push only while he speaks, then still.", "Rail rhythm.",
      dialogue=[("TOMÁS", 0.2, "¿Tu papá sabe que vienes en este tren?", "soft, sincere")],
      marks="[D] he looks frame left. [R] inhale before the question. Cut on his half smile.", refs=("HOJA_tomas", "HOJA_martina", "F09_ambar_asiento_pareja"))
ficha("b2_p4", "Desde el lado de Tomás · 50 mm · quieta", ["Martina a la izquierda, mirando al frente.", "«No… Esa era la idea.»; la mano de él cubre la suya."],
      "Cámara quieta (la v10 ya lo pedía); ella compuesta en el tercio izquierdo.", "Deja el aire del lado de Tomás para que su mano entre desde la derecha.",
      ["MARTINA", "TOMÁS (hand only, entering frame right)"], "Martina, frame left, looks ahead toward the front carriages, never at him. MARTINA — GOAL: keep it short. TACTIC: flat voice, jaw tight in the pause. At the end his hand comes in from frame right and covers hers; she does not look and does not pull away.",
      "Close shot from his side, 50mm, handheld but still.", "The click-click of the briefcase latches enters before the cut.",
      dialogue=[("MARTINA", 0.2, "No. … Esa era la idea.", "flat; the jaw tightens in the pause")],
      marks="[D] she looks frame left, never right. [R] inhale in the pause before «Esa era la idea». [E] hold: she does not take her hand away. [S] latches click before the cut.", refs=("HOJA_martina", "HOJA_tomas", "F09_ambar_asiento_pareja"))
# --- Bloque 3
ficha("b3_p1", "Mismo encuadre que b0_p2 · 30 mm · fija", ["Los cierres saltan solos; la tapa se levanta un dedo."],
      "Mismo encuadre exacto del bloque 0.", "La rima de encuadre dice «es el mismo maletín» sin explicar.",
      ["the briefcase", "the couple's feet"], "Nobody touches the briefcase: its two brass latches snap up on their own, click-click, and the lid lifts a finger's width. ONLY THE LATCHES AND THE LID MOVE.",
      "Floor-level insert, 30mm, locked off, the exact framing of b0_p2.", "Click-click; a faint hiss.", refs=("PROP_maletin_v2", "HOJA_extra_pareja_camisa_azul"))
ficha("b3_p2", "Desde el pasillo, bajo · 28 mm · sube con la niebla", ["La niebla sale y sube por las piernas del hombre."],
      "La cámara sube porque sube la niebla.", "Motivo del movimiento: la sigue, no se adelanta.",
      ["the man in the blue shirt (legs)"], "A thin white mist slides out of the gap, crawls across the floor between the man's shoes and climbs up his legs.",
      "Low from the aisle, 28mm, on a tripod (not handheld); tilts up slowly with the mist, from his shoes to his knees.", "A thin hiss.", refs=("HOJA_extra_pareja_camisa_azul", "PROP_maletin_v2"))
ficha("b3_p3", "De frente sobre el respaldo · 32 mm · en mano leve", ["Despierta tosiendo; la mano al cuello.", "Ella duerme a la derecha."],
      "Igual a la v10, sobre el respaldo de adelante.", "Ya cumple.",
      ["the man in the blue shirt", "his wife (asleep, frame right)"], "He wakes coughing hard, bent over; his wife sleeps on his shoulder, aisle seat, frame right. He looks down: the mist reaches his chest. His RIGHT hand goes to his throat.",
      "Medium two-shot over the seat back, 32mm, handheld, slight.", "Coughing; hiss.", marks="[T] his right hand to his throat. [D] wife frame right.", refs=("HOJA_extra_pareja_camisa_azul", "ESTADO_hombre_azul_infectado"))
ficha("b3_p4", "De frente · 65 mm · quieta", ["Ojos blancos, venas oscuras.", "La cabeza gira hacia ella (derecha)."],
      "Encuadre corrido a la izquierda.", "Deja el aire hacia donde va a girar la cabeza.",
      ["the man in the blue shirt"], "His eyes turn milky white and dark veins climb his neck to the jaw. The coughing stops at once. His head turns slowly to frame right, toward his wife.",
      "Close-up, 65mm, handheld, still.", "Silence where the cough was.", marks="[D] the head turns frame right.", refs=("ESTADO_hombre_azul_infectado",))
ficha("b3_p5", "De frente · 30 mm · sacudida en el impacto", ["Se lanza sobre ella; corte en el impacto."],
      "La sacudida empieza en el golpe, no antes.", "La cámara reacciona a algo que pasa.",
      ["the infected man", "his wife"], "He lunges at her toward frame right. Cut on the impact.",
      "Medium shot, 30mm, locked off until the impact; then the camera jolts for 2–4 frames and settles.", "The hit.", refs=("ESTADO_hombre_azul_infectado", "HOJA_extra_pareja_camisa_azul"))
ficha("b3_p6", "Desde el pasillo · 28 mm · llega tarde a la lectora", ["La lectora se para y grita; el libro cae.", "La niebla cubre el piso."],
      "La cámara parte en el ataque y llega tarde a la lectora.", "«Llega tarde al grito»: el retraso es el miedo de quien sostiene la cámara.",
      ["the woman reading", "passengers waking up", "the attack (soft, frame left)"], "Across the aisle, the woman reading jumps up and screams; her book falls. Other passengers wake up one after another, never in sync. Mist covers the aisle floor.",
      "Wide from the aisle, 28mm, handheld; starts on the attack, then a fast pan arrives late on her.", "Her scream; the distant scream of the next block starts over the tail.",
      marks="[T] she drops the book. [S] distant scream over the tail.", refs=("F08_v2_ambar_bajo",))
# --- Bloque 4
ficha("b4_p1", "Hacia la puerta delantera, ojos de alguien sentado · 28 mm · en mano leve", ["Las cabezas se levantan en ola."],
      "Igual a la v10.", "Ya cumple: reacciones desfasadas.",
      ["passengers", "IVÁN", "CARMEN"], "A muffled scream from the front. Heads come up in a wave: first a passenger near the door, then Iván, who stands, then Carmen, who wakes. Never in sync. Nobody looks into the lens.",
      "Wide toward the front door from seated eye height, 28mm, handheld, slight.", "The distant scream.", refs=("HOJA_ivan", "HOJA_carmen", "F09_ambar_asiento_pareja"))
ficha("b4_p2", "Desde enfrente · 65 mm · en mano", ["Ella sabe; su mano izquierda en el brazo de Tomás.", "Él gira hacia ella."],
      "Igual a la v10.", "Ya cumple.",
      ["MARTINA", "TOMÁS (soft, frame right)"], "She knows. Her LEFT hand closes on Tomás's arm (he is on her left). Tomás, soft at the right edge, turns his head to her.",
      "Close shot, 65mm, handheld.", "Breathing.", marks="[D] Tomás soft at frame right. [T] her left hand closes on his arm.", refs=("HOJA_martina", "HOJA_tomas"))
ficha("b4_p3", "General desde el frente · 24 mm · fija", ["Se apagan las luces; medio segundo de negro; entra el rojo."],
      "Igual a la v10.", "El cambio de luz con causa prueba que la luz tiene fuente.",
      ["all passengers"], "The amber lamps cut out with an electric snap; half a second of black; the red emergency strip on the ceiling comes on.",
      "Wide, 24mm, locked off.", "Electric snap; hum of the red strip.", refs=("F09_ambar_asiento_pareja", "F10_rojo_pasajeros_hacia_puerta"))
ficha("b4_p4", "La ventanita de la puerta delantera · 40 mm · avance seco con el golpe", ["Siluetas se estrellan contra el vidrio."],
      "El avance empieza en el impacto, no antes.", "Lo empuja el golpe.",
      ["infected silhouettes"], "Silhouettes run at the small window of the front door and slam against the glass; the door shakes.",
      "Close on the small window, 40mm, locked off; only at the impact a short fast push toward the glass.", "Bangs on the door.", refs=("F10_rojo_pasajeros_hacia_puerta",))
ficha("b4_p5", "Barrido desde la puerta delantera hasta Hugo · 28 mm", ["La puerta trasera se abre; todos giran.", "Pitazo; «¡Al último vagón! ¡Rápido!»"],
      "El barrido parte donde terminó la mirada del plano anterior.", "Corte donde ya está el ojo; el giro lo motiva el portazo.",
      ["HUGO", "passengers turning"], "The rear door bursts open and Don Hugo comes in with the antique key held high in his RIGHT hand. He blows a short whistle before the voice. HUGO — GOAL: get everyone out. TACTIC: command.",
      "Fast whip pan from the front door to the rear door (follow the grey MP4), 28mm, handheld that settles on Hugo.", "The rear door slam lands before the pan.",
      dialogue=[("HUGO", 0.5, "¡Al último vagón! ¡Rápido!", "shouting, conductor's authority")],
      marks="[R] the whistle is his breath. [T] key high in the right hand. [S] the door slam before the pan.", refs=("HOJA_hugo", "PROP_llave_y_cerradura", "F10_rojo_pasajeros_hacia_puerta"))
ficha("b4_p6", "Corre de espaldas delante del grupo · 28 mm", ["Estampida hacia Hugo; Tomás arrastra a Martina.", "La puerta delantera revienta al fondo."],
      "La cámara corre delante del grupo, no entre ellos.", "Así se leen las caras y la puerta que revienta al fondo en el mismo cuadro.",
      ["TOMÁS", "MARTINA", "CARMEN", "IVÁN", "infected"], "Everyone runs toward Hugo between the seats, hitting seat backs. Tomás drags Martina by the hand; she looks back once. At the far end the front door bursts open and the first silhouettes run in.",
      "Handheld running backward ahead of the group, 28mm, step rhythm.", "Stampede; the front door crash.",
      marks="[T] Tomás drags Martina; each passenger dodges a different seat back.", refs=("HOJA_martina", "HOJA_tomas", "HOJA_carmen", "HOJA_ivan", "F10_rojo_pasajeros_hacia_puerta"))
# --- Bloque 5
ficha("b5_p1", "Cerradura desde la derecha · 40 mm · en mano", ["La llave se traba; Hugo la fuerza."],
      "Mismo encuadre que b5_p6.", "La cerradura es el reloj: el mismo cuadro dos veces hace sentir la espera.",
      ["HUGO (hands and shoulder)"], "Hugo puts the key in; it jams; he forces it with both hands; metal grinding.",
      "Close on the lock from the right, 40mm, handheld.", "Metal grinding; shouting behind.", marks="[T] both hands forcing the key.", refs=("HOJA_hugo", "PROP_llave_y_cerradura", "F04_rojo_puerta_desde_fuelle"))
ficha("b5_p2", "Desde la puerta del último vagón, alto · 20 mm · en mano", ["Iván cierra de un golpe; empuja al grupo.", "Los infectados se acercan por el vidrio."],
      "Más alto y más angular.", "En 2,5 m de fuelle, solo así entran el grupo y la puerta del vagón 5.",
      ["IVÁN", "CARMEN", "MARTINA", "TOMÁS", "infected behind the glass"], "Iván, last out, slams the carriage 5 door behind the group; through its small window the infected run closer. Iván shoves everyone toward Hugo; Carmen ends up last, her back to the carriage 5 door.",
      "Medium from the last carriage's door, high, 20mm, handheld.", "Door slam; running behind the glass.", marks="[T] Iván slams the door and pushes.", refs=("HOJA_ivan", "HOJA_carmen", "F07_rojo_fuelle_vestibulo"))
ficha("b5_p3", "Hacia la ventanita del vagón 5, alto · 26 mm · sacudida", ["El vidrio revienta; un brazo agarra a Carmen."],
      "Cámara alta, sobre la cabeza de Carmen.", "La ventanita y Carmen entran juntas; causa antes que efecto.",
      ["CARMEN", "an infected arm"], "The glass bursts: an infected arm comes through, grabs Carmen by the coat and yanks her back.",
      "Toward the carriage 5 door window, high, 26mm, handheld; jolts with the burst.", "Glass bursting.", refs=("HOJA_carmen", "F07_rojo_fuelle_vestibulo"))
ficha("b5_p4", "Desde el lado izquierdo · 28 mm · en mano", ["Apoya la palma derecha en los vidrios.", "Iván la arranca."],
      "Cámara del lado opuesto a Iván.", "Para que Iván no tape a Carmen.",
      ["CARMEN", "IVÁN"], "Carmen hits the broken door backward; to keep from falling she presses her RIGHT palm on the glass in the frame. Iván grabs her other hand and tears her free; the arm lets go of the coat.",
      "Medium from the left side, 28mm, handheld.", "Her whimper enters before the insert.", marks="[T] right palm on the glass. [S] whimper before the cut.", refs=("HOJA_carmen", "HOJA_ivan"))
ficha("b5_p5", "Inserto de la palma · 50 mm", ["Corte fino y mancha negra rojiza en la palma derecha."],
      "Igual a la v10.", "Desde su fotograma guía.",
      ["CARMEN (right palm only)"], "Carmen's RIGHT palm on the glass shards: a thin cut and a dark red-black stain that comes from the infected arm, not from her.",
      "Insert, 50mm, locked off.", "Whimper.", refs=("HOJA_carmen", "ESTADO_carmen_palma_v2_palma"))
ficha("b5_p6", "Mismo encuadre que b5_p1 · 40 mm", ["La llave gira, clac; Hugo empuja la puerta."],
      "Mismo encuadre que b5_p1.", "La rima del reloj se resuelve.",
      ["HUGO"], "The key turns, clack. Hugo pulls it out, keeps it in his hand and shoves the door with his shoulder.",
      "Close on the lock, 40mm, handheld, same framing as b5_p1.", "The clack of the lock.", marks="[T] key stays in his hand.", refs=("HOJA_hugo", "PROP_llave_y_cerradura"))
ficha("b5_p7", "Desde dentro del último vagón · 24 mm · retrocede", ["Entran en tropel y tropiezan."],
      "Igual a la v10.", "Ya cumple: la cámara retrocede porque ellos avanzan.",
      ["TOMÁS", "MARTINA", "IVÁN", "CARMEN"], "The group stumbles in: Tomás drags Martina, Iván pushes Carmen. Each one walks their own way.",
      "From inside the last carriage, 24mm, handheld, moving back as they come in.", "Feet; breathing.", marks="[T] Tomás drags Martina; Iván pushes Carmen.", refs=("HOJA_martina", "HOJA_tomas", "HOJA_ivan", "HOJA_carmen", "F01_rojo_ultimo_vagon_hacia_puerta"))
ficha("b5_p8", "La puerta desde adentro, desde la derecha · 32 mm", ["Hugo cierra con el cuerpo, aplasta la mano, cierra con llave."],
      "Cámara del lado de la cerradura.", "Se ve la llave girar por dentro sin que Hugo la tape.",
      ["HUGO", "an infected hand"], "Hugo comes in last and shuts the door with his body. An infected hand gets into the gap; he crushes it with the door and locks it from the inside. No bolt; the key leaves the frame low.",
      "Close on the door from the lock side, 32mm, handheld.", "The clack of the lock lands over the cut.", marks="[T] crushes the hand, turns the key. [S] clack over the cut.", refs=("HOJA_hugo", "F03_rojo_puerta_desde_dentro_0-45"))
ficha("b5_p9", "La ventanita · 45 mm · el impacto sacude", ["Una cara se estrella y mancha el vidrio."],
      "Igual a la v10.", "Ya cumple.",
      ["an infected face"], "An infected face slams against the small window and smears it dark.",
      "Close on the small window, 45mm, locked off; the impact shakes the frame.", "The slam.", refs=("F03_rojo_puerta_desde_dentro_0-45",))
# --- Bloque 6
ficha("b6_p1", "Desde el fondo hacia la puerta, bajo · 26 mm · fija", ["Golpes; el grupo retrocede hacia nosotros.", "Un grito lejano; los golpes paran."],
      "Cámara baja entre los asientos.", "Los respaldos en primer término encierran al grupo.",
      ["IVÁN (back against the door)", "TOMÁS", "MARTINA", "CARMEN", "HUGO"], "Violent banging of many hands; the small window full of hands and smears. The group backs toward the camera; Iván leans his back on the door. A new scream far away in carriage 5: the banging stops at once; footsteps fade. Silence: only the train and their breathing.",
      "Wide from the back of the carriage toward the door, low, 26mm, locked off.", "The distant scream is heard before the banging stops.",
      marks="[S] the distant scream before the banging stops.", refs=("HOJA_ivan", "HOJA_martina", "HOJA_tomas", "HOJA_carmen", "F01_rojo_ultimo_vagon_hacia_puerta"))
ficha("b6_p2", "Desde la puerta · 40 mm · fija", ["Se mira la palma, cierra el puño, lo esconde.", "Mira si alguien la vio."],
      "Igual a la v10.", "Ya cumple.",
      ["CARMEN"], "Carmen looks at her cut RIGHT palm, closes it into a fist and hides it inside her coat; then she glances at the others to see if anyone noticed. GOAL: hide it. TACTIC: act normal.",
      "Close shot, 40mm, locked off.", "Breathing; the train.", marks="[T] looks, fist, into the coat. [E] new gesture: she checks who saw.", refs=("HOJA_carmen", "ESTADO_carmen_palma"))
ficha("b6_p3", "Desde la puerta · 28 mm · fija", ["Tomás (izquierda) la mira; Martina (derecha) mira el piso."],
      "Igual a la v10.", "Ya cumple el eje.",
      ["TOMÁS (frame left)", "MARTINA (frame right)"], "Tomás, frame left, turns his head to frame right and looks at Martina. Martina, frame right, looks at the floor.",
      "Two-shot from the door side, 28mm, locked off.", "A gust and the screech of the gangway side door enter in the last half second.",
      marks="[D] Tomás left looking right; Martina right looking down. [S] gust and screech at the end.", refs=("HOJA_tomas", "HOJA_martina", "F05_rojo_tres_cuartos_hacia_puerta"))
# --- Bloque 7
ficha("b7_p1", "Detrás del grupo · 35 mm · en mano leve", ["Tres golpes de persona.", "Todos levantan la cabeza."],
      "Igual a la v10.", "Ya cumple.",
      ["the group from behind"], "Off screen, a gust and the screech of a gangway side door; then three different knocks on the door, with a person's rhythm. Everyone freezes and lifts their heads, each a beat apart.",
      "Medium from behind the group, 35mm, handheld, slight.", "Gust, screech, three knocks.", refs=("F03_rojo_puerta_desde_dentro_0-45",))
ficha("b7_p2", "La ventanita desde adentro · 40 mm · se acerca lento", ["Diego aparece; «¡Martina! ¡Martina, ábreme!»", "Mira hacia atrás: sombras."],
      "El avance es lento y empieza con su cara.", "Su urgencia nos acerca; no hay avance sin él.",
      ["DIEGO (behind the glass)"], "Diego's face lands on the smeared glass: wet hair stuck to his forehead, soaked light canvas jacket, RIGHT sleeve torn and stained dark red-black. Behind him only the dark gangway in red light, no sky, no rain. DIEGO — GOAL: get in. TACTIC: beg. After the line he looks back over his shoulder: shadows move at the far end.",
      "Close on the small window from inside, 40mm, smooth slow push toward the glass on a slider (not handheld).", "His muffled voice through the glass; his gasping.",
      dialogue=[("DIEGO", 0.2, "¡Martina! ¡Martina, ábreme!", "out of breath, pleading, the voice breaks")],
      marks="[R] he gasps before «¡Martina!». [T] palm on the glass. Then a look back over his shoulder.", refs=("ESTADO_diego_mojado_herido_v3", "F03_rojo_puerta_desde_dentro_0-45"))
ficha("b7_p3", "Desde la puerta · 40 mm · en mano leve", ["Martina a la derecha, enfocada.", "Las cabezas se giran hacia ella, una por una."],
      "Igual a la v10.", "Ya cumple: el plano de escucha más importante.",
      ["MARTINA (frame right, sharp)", "TOMÁS, CARMEN, IVÁN (soft, behind)"], "Martina, frame right in the foreground, does not move. Behind her, soft, the heads turn to her one by one: Tomás, Carmen, Iván. Her only new gesture: one single blink after the line.",
      "Close shot from the door side, 40mm, handheld, slight.", "Diego off screen through the glass.",
      dialogue=[("DIEGO (off, through the glass)", 0.1, "¡Te vi en el vagón 2!", "out of breath, the voice cracks")],
      marks="[D] Martina frame right. [E] one single blink after «¡Te vi en el vagón 2!», nothing else.", refs=("HOJA_martina", "HOJA_tomas", "HOJA_carmen", "HOJA_ivan", "F05_rojo_tres_cuartos_hacia_puerta"))
ficha("b7_p4", "Desde la puerta · 40 mm · quieta", ["Tomás a la izquierda, mirando a la derecha.", "«¿No estabas en el baño?»"],
      "Igual a la v10.", "Ya cumple el eje.",
      ["TOMÁS (frame left)"], "Tomás, frame left, looks frame right at Martina. TOMÁS — GOAL: understand. TACTIC: ask slowly, as it lands.",
      "Close shot from the door side, 40mm, handheld, still.", "Knocking keeps on.",
      dialogue=[("TOMÁS", 0.2, "¿No estabas en el baño?", "confused, slow, realising")],
      marks="[D] left of frame, looking right. [R] slow inhale before the line. Cut when the line ends.", refs=("HOJA_tomas", "F05_rojo_tres_cuartos_hacia_puerta"))
ficha("b7_p5", "La ventanita · 45 mm · en mano", ["Diego golpea con la palma izquierda; mira atrás."],
      "Igual a la v10.", "Ya cumple.",
      ["DIEGO"], "Diego slaps the glass with his LEFT palm and looks back again; the shadows are closer.",
      "Close on the small window, 45mm, handheld.", "The slap; footsteps far behind.", marks="[T] left palm against the glass.", refs=("ESTADO_diego_mojado_herido_v3",))
ficha("b7_p6", "Desde la puerta · 40 mm · fija", ["Mira a Tomás y después la manija.", "Corte cuando sus ojos llegan a la manija."],
      "Igual a la v10.", "Ya cumple.",
      ["MARTINA", "HUGO (right hand on the handle, soft foreground)"], "Martina looks frame left at Tomás, then at the door handle next to the camera. In the soft foreground, Hugo's RIGHT hand rests on the handle, waiting. She does not answer. No blink: a fixed stare until the cut, which lands when her eyes reach the handle.",
      "Close shot from the door side, 40mm, locked off.", "The knocking continues over the black.",
      marks="[D] looks frame left, then at the handle by the camera. [E] no blink. [S] knocks over the black.", refs=("HOJA_martina", "HOJA_hugo", "F05_rojo_tres_cuartos_hacia_puerta"))

# ------------------------------------------------------------------------------------------------
VOICE = {
 "TOMÁS": "Chilean man, 31, soft Santiago accent; mid-low voice, calm and polite; when he doubts he lowers his voice and turns cold",
 "MARTINA": "Chilean woman, 29, soft Santiago accent; low, warm, tired, slightly husky voice, almost a whisper; answers too fast when she lies",
 "HUGO": "Chilean man, 62, soft Santiago accent; deep, worn, unhurried voice with a conductor's quiet authority; when he shouts his voice cracks but commands",
 "DIEGO": "Chilean man, 30, soft Santiago accent; warm, raspy voice; under pressure he speaks out of breath and his voice breaks at the end of phrases",
}
LIGHT = {"b0": "Only 2–3 warm amber reading lamps, darkness between them, no added fill; the lamp over the couple's row lights from above, half of each face in shadow.",
         "b1": "Train: the amber reading lamp over the rear door from above, half her face in shadow. Room: a single hard cold downlight from straight above, darkness around it, no fill.",
         "b2": "Only 2–3 warm amber ceiling lamps, darkness between them, no added fill; the lamp above their row lights them from above and slightly in front; the far side of each face in shadow.",
         "b3": "Only 2–3 warm amber reading lamps, darkness between them, no added fill; half of each face in shadow.",
         "b4": "Amber lamps until the blackout, then a single red emergency strip on the ceiling from above, half the face in shadow, no white fill.",
         "b5": "The gangway's red emergency strip from above, half the face in shadow, no white light.",
         "b6": "Red emergency light from above; one cold tube above the door on the inside rims heads and shoulders only.",
         "b7": "Red emergency light from above; Diego only by the cold tube above the glass; the tube rims the group's heads only."}
PLAN = {"b0": "Same carriage in every shot: central aisle, windows on both walls; the couple's pair of seats on the left side (him at the window, her on the aisle); the briefcase under his seat at the aisle end; the woman reading further back across the aisle.",
        "b1": "Same rear door of carriage 2 behind her. Room: bare concrete, one chair without armrests in the centre, a screen on the right wall.",
        "b2": "Same carriage 5 in every shot: pairs of blue seats, the window always on Martina's side (left of the pair), the aisle on Tomás's side.",
        "b3": "Same carriage 2 and the same marks as before: the couple on the left side, the briefcase under his seat, the woman reading further back across the aisle.",
        "b4": "Same carriage 5: front door (where the infected arrive) at one end, rear door (Hugo's door, to the gangway) at the other; Iván and Carmen ahead of Martina and Tomás.",
        "b5": "Same short narrow gangway with no windows: the carriage 5 door with its small window at one end; the last carriage's door with the brass lock plate and handle at the other.",
        "b6": "Same last carriage: one single door with a small mesh window and the cold tube above it; 2+2 seats facing the door; at the far end the black rear window and the conductor's cabin on the left. There is no second door.",
        "b7": "Same last carriage and the same marks; Diego outside in the gangway behind the small window."}
GAIT = {"MARTINA": "quick, small steps, head down", "TOMÁS": "long, careful strides", "CARMEN": "short, heavy, steady steps",
        "IVÁN": "heavy, square, pushing forward", "HUGO": "stiff, slightly stooped"}
ORDER = ["HOJA_martina", "HOJA_tomas", "HOJA_carmen", "HOJA_ivan", "HOJA_hugo", "ESTADO_diego_mojado_herido_v3", "HOJA_extra_pareja_camisa_azul",
         "ESTADO_hombre_azul_infectado", "ESTADO_carmen_palma", "ESTADO_carmen_palma_v2_palma", "PROP_maletin_v2", "PROP_llave_y_cerradura",
         "cuarto_rapto_martina_v2", "PANTALLA_tomas_anden", "F08_v2_ambar_bajo", "F09_ambar_asiento_pareja", "F10_rojo_pasajeros_hacia_puerta",
         "F07_rojo_fuelle_vestibulo", "F04_rojo_puerta_desde_fuelle", "F01_rojo_ultimo_vagon_hacia_puerta", "F03_rojo_puerta_desde_dentro_0-45",
         "F05_rojo_tres_cuartos_hacia_puerta"]
ROLE = lambda r: ("identity and wardrobe only, not framing" if r.startswith(("HOJA", "ESTADO")) else
                  "object only, not framing" if r.startswith("PROP") else "look and light only, NEVER a shot" if r.startswith("F0") or r.startswith("F1")
                  else "set and look only" if r.startswith("cuarto") else "the still image itself")
INT = {"b0": "INT. CARRIAGE 2", "b1": "INT. CARRIAGE 2 / INT. ABDUCTION ROOM", "b2": "INT. CARRIAGE 5", "b3": "INT. CARRIAGE 2", "b4": "INT. CARRIAGE 5",
       "b5": "INT. GANGWAY", "b6": "INT. LAST CARRIAGE", "b7": "INT. LAST CARRIAGE"}

def prompt(sid, dur, f):
    b = sid[:2]
    refs = sorted(set(f["refs"]), key=lambda r: ORDER.index(r) if r in ORDER else 99)
    L = [f"[EUV CAP01 - BLOCK {b[1]} - {INT[b]} - NIGHT - {sid.upper()} - {dur:.1f}s - REAL TIME 24 FPS, NO SLOW MOTION - 9:16 - prueba barata v1]", "",
         "REFERENCES"]
    L += [f"Image {i+1} ({r}): {ROLE(r)}." for i, r in enumerate(refs)]
    L += ["Video 1: the grey previz of this shot, rendered from the real camera and lens: camera, framing, blocking and timing only.", ""]
    L += [f"CAST LOCK: ONLY {', '.join(f['cast']) if f['cast'] else 'NO PEOPLE'}. NOBODY LOOKS INTO THE LENS.", ""]
    L += ["SCENE AND FLOOR PLAN", PLAN[b], "", "LIGHT", LIGHT[b], "", "ACTION", f["action"], ""]
    gaits = [f"{k}: {v}" for k, v in GAIT.items() if any(k in c for c in f["cast"])]
    L += ["DIRECTION"]
    if f["marks"]: L.append(f["marks"])
    L.append("The shot starts one second before the beat, with ordinary life already under way; that second is trimmed in the edit.")
    if gaits: L.append("Gait, always the same words: " + "; ".join(gaits) + ".")
    L += ["", "CAMERA", f["cam_en"], ""]
    L += ["AUDIO (native, generated by the model)"]
    if f["dialogue"]:
        for who, t, line, how in f["dialogue"]:
            L.append(f"At {t:.1f}s {who} says in Spanish: «{line}» — {how}.")
        who_set = sorted({w.split(" ")[0] for w, *_ in f["dialogue"]})
        L.append("AUDIO LOCK: " + " | ".join(f"{w}: {VOICE[w]}" for w in who_set if w in VOICE) + ". Never Mexican, neutral or Spain Spanish. Whoever is not speaking keeps the mouth closed.")
    else:
        L.append("No dialogue in this shot.")
    L += [f["sound"], "",
          "Colored cylinders are blocking only: position, facing and path; body, face and acting come from the character references.",
          "Follow Video 1 for camera position, framing, screen direction and timing; its grey surfaces, flat colours and cone noses are planning marks only.",
          "No music. No subtitles, no captions, no on-screen text."]
    return "\n".join(L)

def main():
    planos = json.load(open(sys.argv[1])); out = sys.argv[2]
    missing = [p["id"] for p in planos["shots"] if p["id"] not in P]
    assert not missing, missing
    json.dump(dict(leyenda=LEYENDA, bloques=BLOQUES, layout=LAYOUT, planos={k: dict(camara=v["camara"], pasa=v["pasa"]) for k, v in P.items()}),
              open(os.path.join(out, "fichas.json"), "w"), ensure_ascii=False, indent=1)
    T = ["# Tabla de cambios por plano · prueba barata del cap. 1", "",
         "El guion v10 queda igual: mismas líneas y mismo orden de beats. Duración = la del plano en la v10 (ya era acción + 0,5 s); ninguna se alargó. La columna «Qué cambié» compara con la cámara que pedía la v10.", "",
         "| Plano | Dur. | Cámara (dirección · lente · movimiento) | Qué cambié | Por qué |", "|---|---:|---|---|---|"]
    for p in planos["shots"]:
        f = P[p["id"]]; T.append(f"| {p['id']} | {p['dur']:.1f} s | {f['camara']} | {f['cambio']} | {f['motivo']} |")
    iguales = sum(1 for v in P.values() if v["cambio"].startswith("Igual"))
    T += ["", f"**Resumen:** {len(P) - iguales} planos con cambios de puesta en escena y {iguales} iguales a la v10 porque ya pasaban la checklist del 07. Total {planos['total']} s."]
    open(os.path.join(out, "tabla_cambios.md"), "w").write("\n".join(T) + "\n")
    D = ["# Prompts de video por plano · prueba barata del cap. 1", "",
         "Borradores. **No se envían sin el OK de Cristián.** Inglés para el modelo; diálogo en español. Voces nativas del modelo (sin pista de ElevenLabs), con su AUDIO LOCK sacado de `produccion/voces.md`. Cada prompt va con el MP4 del gris de ese plano como Video 1 y sus hojas en el orden fijo de la lista.", ""]
    for p in planos["shots"]:
        D += [f"## {p['id']} · {p['dur']:.1f} s", "", "```text", prompt(p["id"], p["dur"], P[p["id"]]), "```", ""]
    open(os.path.join(out, "prompts_video.md"), "w").write("\n".join(D))
    lens = [len(prompt(p["id"], p["dur"], P[p["id"]])) for p in planos["shots"]]
    print(f"{len(P)} fichas · prompts {min(lens)}–{max(lens)} caracteres · {iguales} planos sin cambio")

if __name__ == "__main__":
    main()
