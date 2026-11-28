# -*- coding: utf-8 -*-
"""Génère datos/esa2_a.json (Espagnol A1-A2, format DELE). Bonne réponse écrite en premier, puis placée en rotation."""
import json, random, sys

_pos = [0]
def M(q, opts, e):
    """opts[0] = bonne réponse ; on la place à une position tournante 0-3 pour équilibrer."""
    n = len(opts)
    a = _pos[0] % n; _pos[0] += 1
    o = opts[1:]; o.insert(a, opts[0])
    return {"t": "mcq", "q": q, "o": o, "a": a, "e": e}

def F(q, ans, e):
    return {"t": "fill", "q": q, "a": ans if isinstance(ans, list) else [ans], "e": e}

def O(q, frase, e, seed=0):
    w = frase.split(" ")
    r = random.Random(len(frase) + seed)
    sh = w[:]
    while sh == w:
        r.shuffle(sh)
    return {"t": "order", "q": q, "w": sh, "a": frase, "e": e}

def S(sec, task, lvl, qs, **kw):
    d = {"sec": sec, "task": task, "lvl": lvl, "qs": qs}; d.update(kw); return d

V, G = "Léxico", "Gramática"
L1, L2, L3 = ("Comprensión de lectura – Tarea %d" % i for i in (1, 2, 3))
A1_, A2_ = "Comprensión auditiva – Tarea 1", "Comprensión auditiva – Tarea 2"

sets = []

# ---------------- VOCAB ----------------
sets += [
S("vocab", V, 1, [
 M("Para cortar el pan necesito un ___.", ["cuchillo", "vaso", "plato", "tenedor"], "Couper = cortar → el cuchillo (le couteau). El vaso = le verre, el tenedor = la fourchette."),
 M("Tengo sed. ¿Me das un vaso de ___?", ["agua", "pan", "arroz", "queso"], "Avoir soif = tener sed → on boit de l'eau (agua)."),
 F("Por la mañana tomo el ___: café con leche y una tostada.", ["desayuno"], "Le premier repas = el desayuno ; à midi la comida, le soir la cena."),
 M("La fruta amarilla y larga es el ___.", ["plátano", "tomate", "limón", "melón"], "En Espagne, la banane = el plátano (en Amérique : banana)."),
 M("¿Este plato lleva carne? Soy vegetariano. — No, solo lleva ___.", ["verduras", "pollo", "carne picada", "pescado"], "Végétarien → seulement des légumes (verduras)."),
]),
S("vocab", V, 1, [
 M("El padre de mi madre es mi ___.", ["abuelo", "tío", "primo", "sobrino"], "Le père de la mère = le grand-père (abuelo). Tío = oncle, primo = cousin."),
 M("La hermana de mi padre es mi ___.", ["tía", "abuela", "prima", "hija"], "La sœur du père = la tante (tía)."),
 F("Los hijos de mis tíos son mis ___.", ["primos"], "Les enfants de l'oncle et de la tante = los primos (cousins)."),
 M("Mi hermano tiene dos hijos: son mis ___.", ["sobrinos", "nietos", "primos", "abuelos"], "Les enfants du frère = los sobrinos (neveux)."),
 M("Tengo una hermana ___: tiene diez años y yo veinte.", ["pequeña", "mayor", "alta", "vieja"], "Plus jeune = pequeña (ou menor). Mayor = aînée."),
]),
S("vocab", V, 1, [
 M("Para ir a la playa en verano llevo ___.", ["gafas de sol", "un abrigo", "una bufanda", "guantes"], "Été + plage → gafas de sol (lunettes de soleil)."),
 M("Hace mucho frío. Ponte el ___.", ["abrigo", "bañador", "pantalón corto", "sombrero de paja"], "Il fait froid → el abrigo (le manteau)."),
 F("En Japón hay que quitarse los ___ para entrar en casa.", ["zapatos"], "Les chaussures = los zapatos. Quitarse = enlever."),
 M("¿Qué ___ usas? — La 42.", ["número", "talla", "color", "precio"], "Pour les chaussures on dit « número » ; pour les vêtements « talla »."),
 M("Esta camisa es muy ___: cuesta solo cinco euros.", ["barata", "cara", "larga", "nueva"], "Pas chère = barata ; chère = cara."),
]),
S("vocab", V, 2, [
 M("Para coger el tren primero compro el ___.", ["billete", "boleto de avión", "pasaporte", "recibo"], "En Espagne, le billet de train = el billete."),
 M("El tren sale del ___ número cuatro.", ["andén", "asiento", "aeropuerto", "aparcamiento"], "Le quai = el andén."),
 F("No es un billete de ida y ___, es solo de ida.", ["vuelta"], "Aller-retour = ida y vuelta."),
 M("Perdone, ¿este asiento está ___? — No, puede sentarse.", ["ocupado", "abierto", "cerrado", "lleno de gente"], "Occupé = ocupado. Réponse « non, vous pouvez vous asseoir »."),
 M("El avión llega con dos horas de ___.", ["retraso", "adelanto", "billete", "equipaje"], "Retard = el retraso."),
]),
S("vocab", V, 2, [
 M("Me duele la ___: no puedo comer bien.", ["muela", "rodilla", "espalda", "pierna"], "Une dent (molaire) = la muela. On a du mal à manger."),
 M("Tienes fiebre. Debes ir al ___.", ["médico", "cartero", "peluquero", "fontanero"], "Fièvre → el médico."),
 F("Estoy ___: estornudo y tengo mocos.", ["constipado", "resfriado", "constipada", "resfriada"], "Faux ami : constipado = enrhumé (pas constipé !)."),
 M("En la farmacia compro unas ___ para el dolor de cabeza.", ["pastillas", "tiritas", "gafas", "toallas"], "Mal de tête → des comprimés (pastillas). Tiritas = pansements."),
 M("Me he cortado el dedo. ¿Tienes una ___?", ["tirita", "pastilla", "receta", "manta"], "Pansement = la tirita (Espagne)."),
]),
S("vocab", V, 2, [
 M("Trabajo en un hotel. Recibo a los clientes en la ___.", ["recepción", "cocina", "piscina", "habitación"], "Accueillir les clients → la recepción."),
 M("Una persona que enseña en una escuela es un ___.", ["profesor", "camarero", "enfermero", "conductor"], "Enseigner → profesor."),
 F("Iheb enseña la ciudad a los turistas: es ___.", ["guía", "guía turístico"], "Guide = el/la guía."),
 M("Mi horario es de nueve a cinco. Tengo una ___ para comer a la una.", ["pausa", "reunión", "carta", "firma"], "Pause = la pausa (ou el descanso)."),
 M("Busco trabajo. Envío mi ___ a muchas empresas.", ["currículum", "carta del restaurante", "billete", "pasaporte"], "CV = el currículum (ou CV)."),
]),
S("vocab", V, 2, [
 M("En otoño las hojas de los ___ cambian de color.", ["árboles", "nubes", "ríos", "puentes"], "Les feuilles poussent sur les arbres (árboles)."),
 M("Hoy no hace sol, el cielo está lleno de ___.", ["nubes", "estrellas", "flores", "olas"], "Ciel couvert → nubes (nuages). Attention : la nube est féminin."),
 F("En invierno, en Hokkaido, cae mucha ___.", ["nieve"], "La neige = la nieve ; nevar = neiger."),
 M("El monte Fuji es la ___ más alta de Japón.", ["montaña", "isla", "playa", "costa"], "Le Fuji est une montagne → la montaña."),
 M("Hace mucho ___: ¡cuidado con el paraguas!", ["viento", "calor", "sol", "silencio"], "Le parapluie s'envole s'il y a du vent (viento)."),
]),
S("vocab", V, 3, [
 M("Mi vuelo se ha ___ por la nieve. Saldrá mañana.", ["cancelado", "contestado", "aterrizado", "facturado"], "Annulé = cancelado. Facturar = enregistrer un bagage."),
 M("Antes de subir al avión hay que ___ la maleta grande.", ["facturar", "quitar", "molestar", "recordar"], "Enregistrer un bagage = facturar la maleta."),
 F("Para entrar en el museo hay que hacer ___: hay mucha gente esperando.", ["cola"], "Faire la queue = hacer cola."),
 M("El hotel incluye el desayuno, pero la ___ turística se paga aparte.", ["tasa", "taza", "tarjeta", "tarifa de taxi"], "Faux ami : la tasa = la taxe ; la taza = la tasse."),
 M("Lo siento, no quedan habitaciones libres: el hotel está ___.", ["completo", "cerrado", "vacío", "barato"], "Complet = completo."),
]),
S("vocab", V, 3, [
 M("Mi hermana está ___: el bebé nace en marzo.", ["embarazada", "avergonzada", "enfadada", "cansada"], "Faux ami : embarazada = enceinte ; embarrassée = avergonzada."),
 M("El concierto de piano fue un gran ___: todo el público aplaudió.", ["éxito", "salida", "suceso", "fracaso"], "Le succès = el éxito ; la sortie = la salida."),
 F("Hay que ___ los zapatos antes de entrar en el ryokan.", ["quitarse", "quitar"], "Faux ami : quitar = enlever, pas quitter."),
 M("¿Te molesta si abro la ventana? — En ___, ábrela.", ["absoluto", "total", "seguro", "claro que sí"], "« En absoluto » = pas du tout (sens négatif)."),
 M("El ramen de este sitio está ___: el mejor de Tokio.", ["exquisito", "constipado", "largo", "molesto"], "Exquisito = délicieux."),
]),
S("vocab", V, 2, [
 M("Quiero cambiar dinero. ¿Dónde hay una ___ de cambio?", ["oficina", "oficina de correos", "farmacia", "librería"], "Bureau de change = oficina de cambio."),
 M("Para pagar en el metro de Tokio uso una tarjeta ___.", ["recargable", "de cumpleaños", "postal", "de visita"], "Carte qu'on recharge = tarjeta recargable (Suica, Pasmo)."),
 F("¿Cuánto ___ esta camiseta? — Quince euros.", ["cuesta", "vale"], "Combien ça coûte = ¿cuánto cuesta? / ¿cuánto vale?"),
 M("No llevo efectivo. ¿Puedo pagar con ___?", ["tarjeta", "propina", "cambio", "billete de tren"], "Payer par carte = pagar con tarjeta. Efectivo = espèces."),
 M("Me ha dado mal el ___: le he dado diez euros y me ha devuelto solo dos.", ["cambio", "precio", "recibo", "cajero"], "La monnaie rendue = el cambio (ou la vuelta)."),
]),
]

# ---------------- GRAMMAR ----------------
sets += [
S("grammar", G, 1, [
 M("Iheb ___ tunecino.", ["es", "está", "hay", "tiene"], "Nationalité, identité → ser : es tunecino."),
 M("Hoy ___ muy cansado.", ["estoy", "soy", "hay", "tengo"], "État passager → estar : estoy cansado."),
 F("Madrid ___ en el centro de España.", ["está"], "Localisation d'un lieu → estar."),
 M("Mis amigos ___ simpáticos.", ["son", "están", "hay", "es"], "Caractère → ser, au pluriel : son."),
 O("Remets la phrase dans l'ordre.", "La sopa está muy caliente", "La soupe en ce moment → estar caliente (état)."),
]),
S("grammar", G, 1, [
 M("En mi barrio ___ un parque muy grande.", ["hay", "está", "es", "son"], "Existence d'une chose avec un/una → hay."),
 M("El parque ___ al lado del museo.", ["está", "hay", "es", "tiene"], "Localiser une chose précise (el, la) → está."),
 F("¿___ una farmacia por aquí?", ["Hay"], "Demander si une chose existe → ¿Hay…? (toujours singulier)."),
 M("En la mesa ___ dos vasos.", ["hay", "están", "son", "han"], "Hay est invariable : hay dos vasos."),
 O("Remets la phrase dans l'ordre.", "¿Dónde están los aseos?", "Lieu précis (los aseos) → están."),
]),
S("grammar", G, 1, [
 M("___ problema es fácil.", ["El", "La", "Los", "Las"], "Problema est masculin malgré le -a : el problema."),
 M("Tengo ___ mano fría.", ["la", "el", "un", "los"], "Mano est féminin : la mano."),
 F("Me gusta ___ color azul.", ["el"], "Color est masculin en espagnol (la couleur en français)."),
 M("¿Tienes ___ mapa de Tokio?", ["un", "una", "unos", "unas"], "Mapa est masculin : un mapa."),
 M("Las ___ son muy bonitas.", ["flores", "flors", "flore", "floras"], "Mot terminé par consonne → pluriel en -es : flor → flores."),
]),
S("grammar", G, 2, [
 M("Yo ___ deporte todas las mañanas.", ["hago", "haco", "hace", "hazo"], "Hacer → yo hago."),
 M("¿A qué hora ___ (vosotros) de casa?", ["salís", "salen", "salimos", "saléis"], "Salir avec vosotros : salís."),
 F("Nosotros ___ (poder) venir mañana.", ["podemos"], "Pas de diphtongue avec nosotros : podemos (mais puedo)."),
 M("Ella ___ (querer) un té verde.", ["quiere", "quere", "quiera", "queres"], "e → ie : ella quiere."),
 O("Remets la phrase dans l'ordre.", "Yo no conozco a tu hermano", "Conocer → yo conozco ; « a » devant une personne."),
]),
S("grammar", G, 2, [
 M("A mí me ___ los trenes japoneses.", ["gustan", "gusta", "gusto", "gustamos"], "Gustar s'accorde avec la chose aimée : los trenes → gustan."),
 M("¿___ gusta el anime a vosotros?", ["Os", "Les", "Nos", "Vos"], "À vous (vosotros) → os gusta."),
 F("A mi madre ___ encanta cocinar.", ["le"], "À elle / à lui → le encanta."),
 M("A nosotros no nos ___ el frío.", ["gusta", "gustan", "gustamos", "gustáis"], "El frío est singulier → gusta."),
 O("Remets la phrase dans l'ordre.", "A Iheb le interesa la historia", "Structure : A + personne + le + interesa + chose."),
]),
S("grammar", G, 2, [
 M("¿Ves a Lucía? — Sí, ___ veo.", ["la", "le", "lo", "les"], "Complément direct féminin → la."),
 M("¿Has comprado los billetes? — Sí, ___ he comprado.", ["los", "las", "les", "lo"], "Los billetes (masc. plur.) → los."),
 F("Mañana ___ llamo (a ti).", ["te"], "À toi → te."),
 M("Doy el mapa a los turistas → ___ doy el mapa.", ["Les", "Los", "Le", "Se"], "Complément indirect pluriel → les."),
 O("Remets la phrase dans l'ordre.", "Te lo explico mañana", "Ordre : indirect (te) + direct (lo) + verbe."),
]),
S("grammar", G, 2, [
 M("Esta mañana ___ a las seis.", ["me he levantado", "me levanté ayer", "me levantaba", "me levantaré"], "En Espagne, esta mañana → pretérito perfecto."),
 M("Ayer ___ al museo con mi hermano.", ["fui", "he ido", "iba", "voy"], "Ayer → indefinido : fui."),
 F("¿___ (vosotros) visto el monte Fuji alguna vez?", ["Habéis"], "Expérience → perfecto : habéis visto."),
 M("En 2020 ___ a vivir a Tokio.", ["vine", "he venido", "venía", "vengo"], "Date passée précise → indefinido : vine."),
 O("Remets la phrase dans l'ordre.", "Todavía no he comido hoy", "Hoy + todavía no → perfecto."),
]),
S("grammar", G, 3, [
 M("Cuando ___ niño, vivía en Túnez.", ["era", "fui", "he sido", "estuve"], "Description du passé (enfance) → imperfecto : era."),
 M("Antes siempre ___ al fútbol los domingos.", ["jugaba", "jugué", "he jugado", "juego"], "Habitude passée (siempre, antes) → imperfecto."),
 F("En la estación ___ (haber) mucha gente.", ["había"], "Description passée → había (invariable)."),
 M("Estaba en casa cuando ___ el teléfono.", ["sonó", "sonaba", "ha sonado", "suena"], "Action ponctuelle qui interrompt une description → indefinido."),
 O("Remets la phrase dans l'ordre.", "De pequeño quería ser piloto", "Désir habituel dans l'enfance → imperfecto quería."),
]),
S("grammar", G, 3, [
 M("Este regalo es ___ ti.", ["para", "por", "a", "de"], "Destinataire → para."),
 M("Gracias ___ tu ayuda.", ["por", "para", "de", "con"], "Cause / remerciement → gracias por."),
 F("Voy a Madrid ___ estudiar español.", ["para"], "But (+ infinitif) → para."),
 M("Tokio es ___ grande ___ Osaka.", ["más / que", "más / de", "tan / que", "muy / como"], "Comparatif de supériorité : más + adj + que."),
 M("Mi hermano es ___ alto como yo.", ["tan", "más", "tanto", "muy"], "Égalité : tan + adjectif + como."),
]),
S("grammar", G, 3, [
 M("Mañana ___ visitar el jardín Rikugien.", ["vamos a", "vamos", "vamos de", "vamos en"], "Futur proche : ir a + infinitif."),
 M("Espero que ___ buen tiempo mañana.", ["haga", "hace", "hará", "hacía"], "Esperar que + subjonctif : haga."),
 F("Quiero que tú ___ (venir) conmigo.", ["vengas"], "Querer que + subjonctif : vengas."),
 M("No creo que el museo ___ abierto hoy.", ["esté", "está", "estará", "estaba"], "No creer que + subjonctif : esté."),
 O("Remets la phrase dans l'ordre.", "Llámame cuando llegues al hotel", "Cuando + futur → subjonctif : llegues."),
]),
]

# ---------------- READING ----------------
sets += [
S("reading", L1, 1, [
 M("¿Dónde trabaja Carmen?", ["En un hotel", "En una escuela", "En un restaurante", "En una tienda"], "« Trabajo en la recepción de un hotel »."),
 M("¿Qué hace Carmen los sábados?", ["Va a la piscina", "Trabaja", "Estudia japonés", "Visita a su abuela"], "« Los sábados voy a la piscina »."),
 M("¿Por qué escribe Carmen?", ["Para buscar un amigo de intercambio", "Para reservar un hotel", "Para vender una bici", "Para pedir trabajo"], "Elle cherche quelqu'un pour pratiquer : intercambio."),
], passage="¡Hola! Me llamo Carmen y tengo veinticinco años. Soy de Valencia, pero ahora vivo en Madrid. Trabajo en la recepción de un hotel, en el centro. Me gusta mucho mi trabajo porque hablo con personas de todo el mundo. Los sábados voy a la piscina y los domingos como con mi familia. Estudio japonés desde hace un año y busco un amigo japonés para hacer intercambio: yo le enseño español y él me enseña japonés. ¡Escríbeme!"),
S("reading", L1, 1, [
 M("¿Cuándo está cerrado el museo?", ["Los lunes", "Los domingos", "Los sábados", "Todos los días por la tarde"], "« Lunes: cerrado »."),
 M("¿Cuánto paga un niño de 8 años?", ["Nada", "3 euros", "5 euros", "8 euros"], "« Menores de 12 años: gratis »."),
 M("¿Qué no se puede hacer?", ["Comer dentro de las salas", "Hacer fotos", "Llevar mochila", "Entrar con niños"], "« Prohibido comer y beber en las salas »."),
], passage="MUSEO DE CIENCIAS NATURALES\nHorario: de martes a sábado, de 10:00 a 19:00. Domingos, de 10:00 a 14:00. Lunes: cerrado.\nEntrada general: 5 euros. Estudiantes y mayores de 65 años: 3 euros. Menores de 12 años: gratis.\nSe pueden hacer fotos sin flash. Prohibido comer y beber en las salas.\nLa cafetería está en la planta baja y la tienda del museo, junto a la salida. Visitas guiadas gratuitas los sábados a las 12:00."),
S("reading", L2, 2, [
 M("¿Qué incluye el precio de la excursión?", ["El autobús y la comida", "Solo el autobús", "El hotel y la cena", "La entrada al parque acuático"], "« El precio incluye el autobús, el guía y la comida »."),
 M("¿A qué hora hay que estar en la plaza?", ["A las 8:15", "A las 8:30", "A las 9:00", "A las 18:00"], "Départ 8:30, mais il faut être là un quart d'heure avant : 8:15."),
 M("¿Qué deben llevar los participantes?", ["Calzado cómodo", "Comida", "Dinero para el autobús", "Un paraguas grande"], "« Llevad calzado cómodo »."),
 M("¿Cómo se reserva?", ["Por correo electrónico", "En el autobús", "Por teléfono el mismo día", "En la oficina de turismo"], "« Reservas: excursiones@ayuntamiento.es »."),
], passage="EXCURSIÓN A LA SIERRA DE GUADARRAMA\nEl sábado 14 organizamos una excursión a la montaña para toda la familia. Salida a las 8:30 desde la plaza Mayor; por favor, estad allí quince minutos antes. Volvemos a las 18:00.\nEl precio (25 euros adultos, 15 niños) incluye el autobús, el guía y la comida: bocadillos vegetales, fruta y zumo.\nLlevad calzado cómodo, gorra y agua. Si llueve, la excursión se cambia al sábado siguiente.\nReservas: excursiones@ayuntamiento.es"),
S("reading", L2, 2, [
 M("¿Por qué escribe Marta a Iheb?", ["Para cambiar la fecha del tour", "Para cancelar el viaje", "Para pedir un descuento", "Para dar las gracias"], "Elle demande de passer du mardi au jeudi."),
 M("¿Qué problema tiene el hijo de Marta?", ["No puede caminar mucho", "No come pescado", "Tiene miedo del metro", "No habla inglés"], "« se ha hecho daño en el pie y no puede caminar mucho »."),
 M("¿Qué quiere ver la familia?", ["Tiendas de anime y un mirador", "Un partido de fútbol", "Una playa", "Un parque de atracciones"], "« les encanta el anime » et « ver la ciudad desde arriba »."),
], passage="Hola, Iheb:\n¿Qué tal? Te escribo porque tenemos un pequeño problema con el tour del martes. Mi hijo Pablo se ha hecho daño en el pie jugando al fútbol y no puede caminar mucho. ¿Podemos cambiar el tour al jueves? El médico dice que en dos días estará mejor.\nAdemás, ¿podríamos ir en taxi en lugar de a pie? A los niños les encanta el anime, así que nos gustaría visitar tiendas en Akihabara y también ver la ciudad desde arriba, en algún mirador.\nMuchas gracias y un saludo,\nMarta"),
S("reading", L3, 2, [
 M("Según el texto, ¿qué es la Suica?", ["Una tarjeta recargable", "Un billete de avión", "Una aplicación de mapas", "Un tipo de tren rápido"], "« una tarjeta recargable »."),
 M("¿Dónde se puede usar, además del transporte?", ["En tiendas y máquinas", "Solo en hoteles", "En los aviones", "En ningún otro sitio"], "« también en tiendas, máquinas de bebidas »."),
 M("¿Qué consejo da el autor?", ["Recargarla con efectivo en la estación", "Comprar un coche", "No usar el metro", "Pagar siempre con billetes de tren"], "« recargadla en las máquinas de la estación, con efectivo »."),
], passage="Moverse por Tokio es más fácil de lo que parece. El secreto es la Suica, una tarjeta recargable que sirve para el metro, el tren y el autobús. Solo hay que pasarla por la máquina al entrar y al salir, y el sistema calcula el precio. Pero la Suica no es solo para el transporte: también podéis pagar con ella en tiendas, máquinas de bebidas y algunas taquillas de museos. Mi consejo: recargadla en las máquinas de la estación, con efectivo, y llevad siempre un poco de saldo. Así no perderéis tiempo comprando billetes."),
S("reading", L3, 3, [
 M("¿Qué dice el texto sobre la propina en Japón?", ["Que no es costumbre", "Que es obligatoria", "Que es del 10 %", "Que se deja solo en taxis"], "« en Japón no es costumbre dejar propina »."),
 M("¿Qué puede pasar si dejas dinero en la mesa?", ["Que el camarero te lo devuelva", "Que te cobren más", "Que no te dejen entrar otra vez", "Que llamen a la policía"], "« es posible que el camarero salga corriendo detrás de ti para devolvértelo »."),
 M("¿Cómo se puede agradecer un buen servicio, según el autor?", ["Diciendo «gracias» en japonés", "Dejando una propina grande", "Comprando un regalo caro", "Escribiendo una carta"], "« basta con un « arigatō » y una sonrisa »."),
 M("La palabra «sin embargo» en el texto expresa…", ["una oposición", "una consecuencia", "un ejemplo", "una hora"], "Sin embargo = cependant → opposition."),
], passage="Muchos turistas españoles se preguntan cuánto deben dejar de propina en Japón. La respuesta sorprende: nada. En Japón no es costumbre dejar propina, ni en restaurantes ni en taxis ni en hoteles. El buen servicio se considera parte del trabajo. Es más, si dejáis unas monedas en la mesa, es posible que el camarero salga corriendo detrás de vosotros para devolvéroslas. Sin embargo, eso no significa que los japoneses no valoren el agradecimiento. Para dar las gracias, basta con un «arigatō» y una sonrisa. Y si el guía ha sido estupendo, una buena reseña en internet vale más que cualquier billete."),
S("reading", L3, 3, [
 M("¿Por qué empezó Lucía a estudiar japonés?", ["Porque le encantaba el anime", "Por su trabajo", "Porque vivía en Japón", "Porque su padre es japonés"], "« empecé a estudiar japonés porque me encantaba el anime »."),
 M("¿Qué fue lo más difícil para ella?", ["Los kanji", "La pronunciación", "La comida", "El clima"], "« Lo más difícil fueron los kanji »."),
 M("¿Qué hace Lucía ahora?", ["Trabaja como traductora", "Estudia en Tokio", "Es guía en Madrid", "Enseña anime"], "« Ahora trabajo como traductora »."),
], passage="Cuando tenía quince años, empecé a estudiar japonés porque me encantaba el anime. Al principio era muy divertido: aprendía palabras de mis series favoritas y las repetía en voz alta. Lo más difícil fueron los kanji; había días en que pensaba que nunca iba a terminar. Sin embargo, no lo dejé. Hace tres años fui a Tokio por primera vez y pude hablar con la gente sin problemas. ¡Qué pasada! Ahora trabajo como traductora de libros y videojuegos, y todavía veo anime, aunque menos que antes. Mi consejo para los estudiantes: estudiad un poco cada día; es mejor que estudiar mucho un solo día."),
]

# ---------------- LISTENING ----------------
sets += [
S("listening", A1_, 1, [
 M("¿Qué pide el cliente?", ["Un té verde y un bocadillo vegetal", "Un café y un zumo", "Agua y una ensalada", "Un té y una tarta"], "« un té verde y un bocadillo vegetal »."),
 M("¿Cuánto cuesta todo?", ["Seis euros con cincuenta", "Cinco euros", "Seis euros", "Siete euros con cincuenta"], "« Son seis euros con cincuenta »."),
 M("¿Cómo paga el cliente?", ["Con tarjeta", "En efectivo", "Con el móvil", "No paga"], "« ¿Puedo pagar con tarjeta? — Sí, claro »."),
], audio="W: Hola, buenos días. ¿Qué te pongo?\nM: Hola. Un té verde y un bocadillo vegetal, por favor.\nW: ¿Para tomar aquí o para llevar?\nM: Para llevar.\nW: Muy bien. Son seis euros con cincuenta.\nM: ¿Puedo pagar con tarjeta?\nW: Sí, claro. Aquí tienes."),
S("listening", A1_, 1, [
 M("¿A qué hora sale el tren a Valencia?", ["A las 10:45", "A las 10:15", "A las 11:45", "A las 9:45"], "« con salida a las diez y cuarenta y cinco »."),
 M("¿De qué vía sale?", ["De la vía 7", "De la vía 2", "De la vía 17", "De la vía 4"], "« efectuará su salida por la vía siete »."),
 M("¿Qué pide el anuncio a los viajeros?", ["Que tengan el billete preparado", "Que compren comida", "Que esperen en la cafetería", "Que llamen por teléfono"], "« tengan preparado su billete »."),
], audio="Atención, por favor. El tren con destino Valencia, con salida a las diez y cuarenta y cinco, efectuará su salida por la vía siete. Se ruega a los señores viajeros que tengan preparado su billete y su documento de identidad. Gracias."),
S("listening", A1_, 2, [
 M("¿Qué busca la mujer?", ["El museo del Prado", "Una farmacia", "La estación de tren", "Su hotel"], "« ¿Sabes dónde está el museo del Prado? »."),
 M("¿Cómo puede ir?", ["A pie, en unos diez minutos", "En taxi", "En metro, dos paradas", "En autobús"], "« Puedes ir andando, son unos diez minutos »."),
 M("¿Qué hay al final de la calle?", ["Una fuente grande", "Un puente", "Un mercado", "Un parque pequeño"], "« al final de la calle verás una fuente grande »."),
], audio="W: Perdona, ¿sabes dónde está el museo del Prado?\nM: Sí, claro. Está muy cerca. Puedes ir andando, son unos diez minutos.\nW: ¡Genial! ¿Por dónde voy?\nM: Sigue todo recto por esta calle. Al final de la calle verás una fuente grande. Allí giras a la derecha y el museo está enfrente.\nW: Muchas gracias.\nM: De nada. ¡Que lo disfrutes!"),
S("listening", A2_, 2, [
 M("¿Cuántas personas hay en el grupo?", ["Doce", "Diez", "Veinte", "Dos"], "« Somos doce personas »."),
 M("¿Dónde se reúne el grupo después de la pausa?", ["Delante de la torre", "En el hotel", "En la estación", "En el restaurante"], "« nos vemos delante de la torre »."),
 M("¿Cuánto dura la pausa?", ["Veinte minutos", "Diez minutos", "Una hora", "Media hora"], "« una pausa de veinte minutos »."),
], audio="M: Bueno, ¿estáis todos? Somos doce personas… sí, perfecto. Ahora hacemos una pausa de veinte minutos. Podéis ir al baño, comprar agua o hacer fotos.\nW: Perdona, Iheb, ¿dónde nos vemos después?\nM: Nos vemos aquí, delante de la torre, a las once y media. Por favor, sed puntuales, porque el tren sale a las doce.\nW: Vale, gracias."),
S("listening", A2_, 2, [
 M("¿Qué problema tiene el cliente?", ["La ducha no tiene agua caliente", "No tiene toallas", "La habitación es pequeña", "No funciona la televisión"], "« la ducha no tiene agua caliente »."),
 M("¿Qué le ofrece la recepcionista?", ["Cambiar de habitación", "Un descuento", "Un desayuno gratis", "Llamar a un taxi"], "« le podemos cambiar a la habitación 410 »."),
 M("¿En qué planta está la nueva habitación?", ["En la cuarta", "En la primera", "En la segunda", "En la décima"], "410 → cuarta planta, « en la cuarta planta »."),
], audio="M: Buenas noches. Estoy en la habitación 215 y la ducha no tiene agua caliente.\nW: Lo siento mucho, señor. El técnico no está ahora. Si quiere, le podemos cambiar a la habitación 410.\nM: ¿Está en otra planta?\nW: Sí, en la cuarta planta. Es un poco más grande y tiene vistas al parque.\nM: Perfecto, muchas gracias.\nW: A usted. Aquí tiene la llave."),
S("listening", A2_, 3, [
 M("¿Por qué no fue Javier a la excursión?", ["Porque estaba enfermo", "Porque tenía trabajo", "Porque llovía", "Porque perdió el tren"], "« estuve en la cama con fiebre »."),
 M("¿Qué vio Ana en la excursión?", ["El monte Fuji sin nubes", "Un partido de béisbol", "Nieve en la playa", "Un festival de música"], "« se veía el Fuji sin una nube »."),
 M("¿Qué van a hacer el próximo sábado?", ["Repetir la excursión juntos", "Ir al cine", "Comer en casa de Ana", "Nada, Ana trabaja"], "« ¿Y si vamos juntos el sábado que viene? — ¡Vale! »."),
], audio="W: ¡Javier! ¿Por qué no viniste ayer a la excursión?\nM: Uf, no pude. Estuve en la cama con fiebre todo el día. ¿Qué tal fue?\nW: ¡Fue una pasada! Hacía un tiempo perfecto y se veía el Fuji sin una nube. Hicimos un montón de fotos.\nM: ¡Qué envidia! Yo nunca lo he visto de cerca.\nW: Pues… ¿y si vamos juntos el sábado que viene? Yo repito encantada.\nM: ¡Vale! Si estoy bien, claro."),
S("listening", A2_, 2, [
 M("¿Qué tiempo hará mañana en el norte?", ["Lloverá", "Hará sol", "Nevará", "Hará mucho calor"], "« En el norte, lluvia durante todo el día »."),
 M("¿Dónde hará más calor?", ["En el sur", "En el norte", "En el centro", "En las islas del norte"], "« En el sur, sol y hasta treinta grados »."),
 M("¿Qué recomienda el locutor en el centro?", ["Llevar una chaqueta por la noche", "No salir de casa", "Ir a la playa", "Llevar paraguas"], "« por la noche refresca, así que llevad una chaqueta »."),
], audio="Y ahora, el tiempo para mañana. En el norte, lluvia durante todo el día y bastante viento. En el centro, cielos despejados por la mañana, pero por la noche refresca, así que llevad una chaqueta. En el sur, sol y hasta treinta grados: un día perfecto para la playa. ¡Buen fin de semana!"),
]

# ---------------- WRITING / SPEAKING ----------------
sets += [
S("writing", "Expresión e interacción escritas – Tarea 1", 2, [],
  passage="Un amigo español, Daniel, va a visitar Tokio el mes que viene y te pide consejos. Escríbele un correo (70-90 palabras) en el que:\n- le saludas y le dices que te alegras de su visita;\n- le recomiendas dos lugares para visitar y explicas por qué;\n- le das un consejo práctico (transporte, comida o dinero);\n- le propones quedar un día.",
  model="¡Hola, Daniel!\n¡Qué bien que vengas a Tokio! Me alegro mucho.\nTe recomiendo dos lugares: primero, el cruce de Shibuya, porque es impresionante ver a tanta gente cruzando a la vez. Segundo, el jardín de Shinjuku, que es precioso y muy tranquilo. Un consejo práctico: compra una tarjeta Suica en el aeropuerto; con ella puedes pagar el metro, el tren e incluso en las tiendas. Además, en Japón no se deja propina.\n¿Quedamos el sábado para comer juntos? Conozco un restaurante halal buenísimo.\nUn abrazo,\nIheb",
  tips=["Réponds aux quatre points de la consigne : l'examinateur les coche un par un.",
        "Utilise des connecteurs simples : primero, además, porque, también.",
        "Salutation et formule finale de mail amical : « ¡Hola, …! » / « Un abrazo, … ».",
        "Respecte le nombre de mots (70-90) : ni trop court, ni trop long."]),
S("speaking", "Expresión e interacción orales – Tarea 2", 2, [],
  passage="Habla durante 2-3 minutos sobre tu trabajo o tus estudios. Puedes hablar de:\n- qué haces y dónde;\n- cómo es un día normal para ti;\n- qué te gusta y qué no te gusta de tu trabajo;\n- tus planes para el futuro.",
  model="Soy guía turístico en Tokio. Trabajo sobre todo con grupos pequeños de turistas que vienen de Europa y, ahora, también de España y Latinoamérica. Un día normal, me levanto a las seis, desayuno y salgo de casa a las siete y media. Normalmente quedo con el grupo en la estación y visitamos barrios como Asakusa o Shibuya, mercados y miradores. Lo que más me gusta es conocer a personas de todo el mundo. Lo que no me gusta tanto es caminar con mucho calor en verano. En el futuro me gustaría hablar español con fluidez y crear rutas nuevas para familias. ¡Ojalá pueda hacerlo pronto!",
  tips=["Structure ton monologue : présentation, journée type, goûts, projets.",
        "Varie les temps : présent pour la routine, futur ou « me gustaría » pour les projets.",
        "Si tu bloques, reformule avec un mot simple au lieu de t'arrêter.",
        "Utilise des expressions naturelles : « lo que más me gusta es… », « normalmente… »."]),
]

out = sys.argv[1]
json.dump(sets, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(sets), "sets")
