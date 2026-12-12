#!/usr/bin/env python3
"""Genera las guías de clase: /clases/ y /clases/<clase>/.

Uso (desde la raíz del repo):  python tools/guias.py
El contenido vive en este archivo (CLASES); las páginas de /clases/ no se editan a mano.
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

NAV = """<div class="fh-nav"><div class="wrap">
  <a class="fh-brand" href="/"><img src="/assets/img/icon-192.png?v=2" alt="" width="38" height="38"><span>Forjaz</span></a>
  <button class="fh-burger" aria-expanded="false" aria-controls="menu">MENÚ</button>
  <nav class="fh-links" id="menu" aria-label="Principal">
    <a href="/clases/" aria-current="page">Clases</a><a href="/#mundo">Mundo</a><a href="/#trailer">Tráiler</a><a href="/#descargar">Descargar</a><a href="/avances/">Avances</a><a href="/changelog/">Changelog</a><a href="/discord/" target="_blank" rel="noopener"><svg viewBox="0 0 127.14 96.36" width="17" height="13" aria-hidden="true" style="vertical-align:-1px;margin-right:6px"><path fill="#8c9bff" d="M107.7,8.07A105.15,105.15,0,0,0,81.47,0a72.06,72.06,0,0,0-3.36,6.83A97.68,97.68,0,0,0,49,6.83,72.37,72.37,0,0,0,45.64,0,105.89,105.89,0,0,0,19.39,8.09C2.79,32.65-1.71,56.6.54,80.21h0A105.73,105.73,0,0,0,32.71,96.36,77.7,77.7,0,0,0,39.6,85.25a68.42,68.42,0,0,1-10.85-5.18c.91-.66,1.8-1.34,2.66-2a75.57,75.57,0,0,0,64.32,0c.87.71,1.76,1.39,2.66,2a68.68,68.68,0,0,1-10.87,5.19,77,77,0,0,0,6.89,11.1A105.25,105.25,0,0,0,126.6,80.22h0C129.24,52.84,122.09,29.11,107.7,8.07ZM42.45,65.69C36.18,65.69,31,60,31,53s5-12.74,11.43-12.74S54,46,53.89,53,48.84,65.69,42.45,65.69Zm42.24,0C78.41,65.69,73.25,60,73.25,53s5-12.74,11.44-12.74S96.23,46,96.12,53,91.08,65.69,84.69,65.69Z"/></svg>Discord</a>
  </nav>
</div></div>"""

FOOT = """<footer class="fh-foot"><div class="wrap">
  <b>FORJAZ</b>
  <p>Juego en desarrollo. Las capturas, textos y música son del propio proyecto.<br>Habilidades, nombres y cifras pueden cambiar con el equilibrio del juego.</p>
</div></footer>

<script src="/assets/js/site.js?v=2" defer></script>
</body>
</html>
"""


def head(title, desc, url, image):
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<meta name="theme-color" content="#110e0b">
<meta property="og:type" content="article">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="https://forjaz.app{url}">
<meta property="og:image" content="https://forjaz.app{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/icon-192.png?v=2" type="image/png">
<link rel="preload" href="/assets/fonts/Cinzel.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/fonts.css">
<link rel="stylesheet" href="/assets/css/site.css?v=8">
</head>
<body>

{NAV}
"""


# Cada hechizo: (nombre, etiqueta, descripción). Cada camino: clave de imagen, nombre, lema,
# identidad, cómo se juega (lista), hechizos y consejo de arena.
CLASES = [
    {
        "slug": "guerrero", "nombre": "Guerrero", "pill": "war", "tipo": "Cuerpo a cuerpo",
        "foto": "/assets/img/juego/clase-guerrero.webp?v=3", "fondo": "/assets/img/juego/fondo-guerrero.webp?v=3",
        "accion": ("/assets/img/juego/accion-guerrero.webp?v=3", "Un guerrero aguanta el fuego de un mago en pleno duelo", 1600, 900),
        "lema": "Acero, placas y Furia. Se lanza sobre su objetivo, no lo deja escapar y lo castiga golpe a golpe.",
        "stats": [("Recurso", "Furia"), ("Armadura", "placas"), ("Alcance", "cuerpo a cuerpo"), ("Dificultad", "baja")],
        "papel": [
            "El Guerrero es la clase más directa: llega al rival, se queda pegado a él y gana a base de golpes. Lleva la armadura más pesada del juego, así que perdona los errores mejor que ninguna otra.",
            "Su recurso es la <b>Furia</b>: empieza vacía y se llena al golpear y al recibir golpes. No se guarda: se gasta en cuanto la tienes. Por eso el Guerrero es más peligroso cuanto más dura la pelea.",
            "Además aprende tres actitudes con sus misiones de clase: la <b>Actitud del Matarife</b> (sangrados más fuertes), la <b>Actitud del Cadalso</b> (más daño y más Furia) y la <b>Actitud de la Muralla</b> (aguantas más y pegas menos). Las dos primeras tienen un precio: también recibes algo más de daño.",
            "Su punto débil es la distancia. Un rival que lo frena y se aleja le quita su daño; casi todo su juego consiste en no dejar que eso pase.",
        ],
        "base": [
            ("Tajo Feroz", "Golpe principal", "Tu golpe de siempre: descarga en él la Furia que te sobre."),
            ("Embestida", "Acercarse", "Cargas contra un enemigo a media distancia, lo aturdes un instante y ganas Furia."),
            ("Corte de Tendón", "Frenar", "Ralentiza al objetivo a la mitad durante un buen rato. Imprescindible contra quien huye."),
            ("Golpe de pomo", "Cortar hechizos", "Interrumpe el hechizo del rival y le bloquea esa magia unos segundos."),
            ("Golpe ejecutor", "Remate", "Hace el doble de daño a quien tiene poca vida. Guárdalo para el final."),
            ("Golpe rompeescudos", "Contra escudos", "Hace añicos todos los escudos de absorción del objetivo."),
            ("Ira inquebrantable", "Contra el miedo", "Te quita el miedo y te hace inmune a él unos segundos. Se puede usar asustado."),
            ("Reflejo de acero", "Defensa", "El próximo hechizo dirigido contra ti vuelve a su dueño. Pide escudo."),
        ],
        "caminos": [
            {
                "img": "guerrero_carnicero", "nombre": "Berserker", "lema": "Sangre y frenesí",
                "identidad": "Daño constante que se acumula. Tus golpes críticos abren <b>Herida profunda</b>, un sangrado que se apila hasta tres veces y que ninguna armadura detiene. Aunque el rival se aleje, sigue perdiendo vida, y tus golpes le estropean las curaciones.",
                "juego": [
                    "Entra con Embestida y abre con <b>Desgarro</b> para dejar el sangrado puesto.",
                    "Usa <b>Sed de Sangre</b> cada vez que esté lista: pega, te cura un poco y corta a la mitad las curaciones del rival.",
                    "<b>Remolino de Hojas</b> cuando salte la <b>Oleada sangrienta</b>: sale más barato y pega más.",
                    "Si el <b>Tajo de gracia</b> te regala un Golpe ejecutor, úsalo al momento: remata aunque al rival le quede mucha vida.",
                    "Cuando el rival flojee, activa <b>Sed de Guerra</b>: durante diez segundos todos tus golpes abren heridas.",
                ],
                "hechizos": [
                    ("Sed de Sangre", "Sustituye a Tajo Feroz", "Golpe que te cura un poco y corta a la mitad las curaciones del objetivo."),
                    ("Desgarro", "Apoyo", "Sangrado largo que ignora la armadura; mientras dura, el rival se cura menos."),
                    ("Furia indómita", "Apoyo", "Te libra de miedo, transformación y frenos, y te hace inmune al control un momento."),
                    ("Remolino de Hojas", "Hechizo del camino", "Giras con el arma: dañas y frenas a los que tengas alrededor."),
                    ("Sed de Guerra", "Talento final", "Más daño y más velocidad durante diez segundos; todo golpe abre Herida profunda y ganas más Furia."),
                ],
                "arena": "Ideal contra rivales escurridizos y contra los que se curan: no necesitas tenerlos siempre a tiro, basta con mantener las heridas abiertas. Guarda Furia indómita para el control que de verdad te deja vendido.",
            },
            {
                "img": "guerrero_verdugo", "nombre": "Verdugo", "lema": "Armas y ejecución",
                "identidad": "Aturdir y pegar. El Verdugo deja quieto al rival, le descarga el <b>Mazazo</b> mientras no puede responder y lo termina con el mejor <b>Golpe ejecutor</b> del juego: cuanta menos vida le queda al objetivo, más miedo das.",
                "juego": [
                    "Embestida y, justo después, <b>Mazazo</b>: con <b>Impulso de Carga</b>, el golpe que sigue a la carga pega más.",
                    "<b>Golpe conmocionador</b> para aturdir cuatro segundos y pegar sin respuesta.",
                    "<b>Onda de choque</b> si tienes a varios delante: los aturde a todos.",
                    "Con el rival por debajo de un tercio de vida, <b>Golpe ejecutor</b>: hace el doble.",
                    "<b>Tormenta de acero</b> cuando te quieran controlar: golpeas a tu alrededor y eres inmune al control.",
                ],
                "hechizos": [
                    ("Mazazo", "Sustituye a Tajo Feroz", "Golpe brutal, aún más fuerte contra rivales aturdidos si coges el talento."),
                    ("Golpe conmocionador", "Apoyo", "Aturde cuatro segundos."),
                    ("Onda de choque", "Hechizo del camino", "Una onda sale por delante de ti: daña y aturde a todos los que alcanza."),
                    ("Tormenta de acero", "Talento final", "Torbellino que te hace inmune a todo control seis segundos; además, cada cierto tiempo tu golpe principal es crítico seguro."),
                ],
                "arena": "Es el camino de ráfaga. No lo gastes todo al principio: aturde, baja al rival hasta un tercio y entonces suelta el remate. Contra magos, la Tormenta de acero anula su control justo cuando más lo necesitan.",
            },
            {
                "img": "guerrero_baluarte", "nombre": "Baluarte", "lema": "Espada, escudo y aguante",
                "identidad": "Espada, escudo y paciencia. Hace menos daño que sus hermanos, pero recibe muchísimo menos y es quien protege al grupo en las mazmorras. En la arena gana por desgaste. Sus mejores defensas piden llevar escudo.",
                "juego": [
                    "Pégate al rival y usa <b>Golpe de escudo</b> cuando prepare un hechizo: lo corta y lo aturde.",
                    "<b>Estruendo</b> para dañar a los que tengas alrededor y que peguen menos.",
                    "<b>Reflejo de acero</b> antes de un hechizo grande: tú siempre llevas el escudo puesto.",
                    "<b>Bastión alzado</b> cuando te vayan a golpear fuerte: bloqueas los golpes de frente durante diez segundos.",
                    "<b>Rabia sanadora</b> para recuperarte y <b>Muro de escudos</b> cuando el rival lo suelte todo.",
                ],
                "hechizos": [
                    ("Provocar", "Apoyo", "Obliga a un monstruo a atacarte a ti. Viene con la pasiva del camino y solo funciona contra monstruos."),
                    ("Rabia sanadora", "Apoyo", "Convierte Furia en vida: una cura al instante y otra poco a poco."),
                    ("Bastión alzado", "Apoyo", "Bloqueas los golpes y disparos de frente durante diez segundos. Pide escudo."),
                    ("Golpe de escudo", "Sustituye a Tajo Feroz", "Daña, interrumpe el hechizo y aturde un instante. Pide escudo."),
                    ("Estruendo", "Hechizo del camino", "Golpeas el suelo: daño alrededor y enemigos que pegan menos. Mucha amenaza."),
                    ("Muro de escudos", "Talento final", "Un escudo que absorbe daño durante diez segundos, y algo más de armadura siempre."),
                ],
                "arena": "No ganarás rápido, pero es muy difícil que te ganen. Brilla contra magos, a los que cortas y devuelves hechizos. En las mazmorras, usa Provocar para que los monstruos te miren a ti.",
            },
        ],
        "empezar": [
            "Empieza cada pelea con <b>Embestida</b>: te acerca, aturde y te da la primera Furia.",
            "No guardes Furia: con la barra llena estás perdiendo daño.",
            "Pon <b>Corte de Tendón</b> en cuanto llegues al rival; refréscalo antes de que se acabe.",
            "Deja que el ataque automático trabaje: no te alejes del objetivo sin motivo.",
            "Fuera de la arena, repara tu equipo en los herreros de la ciudad: una pieza rota no da nada.",
        ],
        "pvp": [
            "<b>Contra el Mago:</b> guarda Golpe de pomo para su hechizo largo, no para el primero que veas. Si se pone un escudo, Golpe rompeescudos. Si te congela, espera: Embestida no funciona estando atrapado.",
            "<b>Contra el Cazador:</b> no persigas en línea recta. Carga, frena con Corte de Tendón y vigila el suelo: sus trampas te esperan donde vas a pisar.",
            "<b>Contra el Brujo:</b> Ira inquebrantable es tu respuesta al Pavor: úsala asustado y sigue corriendo, pero hacia él.",
            "<b>Contra otro Guerrero:</b> gana quien mejor reparte el control y llega al final con el Golpe ejecutor listo.",
            "El control repetido dura cada vez menos: dos aturdimientos seguidos valen menos que uno ahora y otro dentro de un rato.",
        ],
        "paraquien": "Para quien quiere entrar al combate sin rodeos y aprender el juego con una clase que aguanta. Si es tu primer personaje, es la mejor elección. Si te gusta proteger a los demás, el camino del Baluarte es el tuyo.",
    },
    {
        "slug": "mago", "nombre": "Mago", "pill": "mag", "tipo": "A distancia",
        "foto": "/assets/img/juego/clase-mago.webp?v=3", "fondo": "/assets/img/juego/fondo-mago.webp?v=3",
        "accion": ("/assets/img/juego/accion-mago.webp?v=3", "Un mago lanza un hechizo sobre su rival", 1600, 900),
        "lema": "Fuego, hielo y energía arcana. Controla el combate desde lejos y lo decide con un par de hechizos bien colocados.",
        "stats": [("Recurso", "Maná"), ("Armadura", "tela"), ("Alcance", "a distancia"), ("Dificultad", "media")],
        "papel": [
            "El Mago hace mucho daño desde lejos y tiene las mejores herramientas de control: frena, transforma, corta hechizos y se teletransporta. A cambio, lleva tela: si lo alcanzan, cae rápido.",
            "Sus hechizos fuertes tienen <b>tiempo de preparación</b>: mientras los lanzas no puedes moverte, y si te mueves se cancelan (salvo que un talento diga lo contrario). Jugar bien al Mago es saber cuándo puedes plantarte y cuándo toca correr.",
            "Su recurso es el <b>Maná</b>: empieza lleno y se gasta con cada hechizo. En combate se recupera muy despacio, así que no lo derroches y elige bien cuándo lanzar. Fuera de combate vuelve rápido, y beber lo acelera aún más.",
        ],
        "base": [
            ("Descarga de escarcha", "Hechizo principal", "Proyectil de hielo que además ralentiza al objetivo."),
            ("Esfera Ígnea", "Instantáneo", "Fuego al momento, se puede lanzar corriendo."),
            ("Polimorfia", "Control", "Convierte al rival en un monito inofensivo durante unos segundos. Cualquier daño lo rompe."),
            ("Destello", "Escape", "Te teletransporta hacia delante y te libra de frenos y congelaciones."),
            ("Cortahechizos", "Cortar hechizos", "Interrumpe el hechizo del rival y le bloquea esa magia unos segundos."),
            ("Escudo de maná", "Defensa", "Absorbe daño a costa de tu maná; sin maná, se rompe."),
            ("Hurto arcano", "Robar mejoras", "Le quitas al rival una mejora mágica y te la quedas tú."),
            ("Sepulcro de escarcha", "Emergencia", "Te encierras en hielo: inmune a todo unos segundos, pero sin poder actuar. Se puede usar aturdido."),
        ],
        "caminos": [
            {
                "img": "mago_piromante", "nombre": "Piromante", "lema": "Fuego y explosiones",
                "identidad": "Fuego que se queda. Tus críticos de fuego prenden <b>Ignición</b>, un daño continuo que se apila, y tu hechizo principal pasa a ser la <b>Lanza de Magma</b>, lenta pero demoledora. Mitad daño directo, mitad quemaduras.",
                "juego": [
                    "Planta la <b>Semilla ígnea</b> y deja que arda mientras haces lo demás.",
                    "Lanza <b>Lanza de Magma</b> cuando tengas unos segundos de calma.",
                    "Entre medias, <b>Esfera Ígnea</b> en movimiento.",
                    "Con dos críticos de fuego, tu siguiente Lanza sale al instante y en movimiento: no la desperdicies.",
                    "Si se te echan encima, <b>Onda de brasas</b> los aparta y los frena.",
                ],
                "hechizos": [
                    ("Lanza de Magma", "Sustituye a Descarga de escarcha", "Gran proyectil de fuego con tres segundos de preparación."),
                    ("Onda de brasas", "Apoyo", "Estallido que daña, empuja y ralentiza a quien tengas cerca."),
                    ("Semilla ígnea", "Hechizo del camino", "Instantánea: quema al objetivo durante doce segundos."),
                    ("Llamas errantes", "Elige estilo", "Lanzas la Lanza de Magma en movimiento, aunque tarda un poco más. Excluye Horno."),
                    ("Horno", "Elige estilo", "Cuanto más rato quieto, más pega tu fuego. Excluye Llamas errantes."),
                    ("Racha ígnea", "Talento final", "Cada crítico de fuego suma una carga; con dos, tu siguiente Lanza de Magma sale al instante."),
                ],
                "arena": "Tu daño no desaparece cuando el rival se esconde tras un pilar: las quemaduras siguen. Pierdes el freno de la Descarga de escarcha, así que apóyate en Onda de brasas y Destello para mantener la distancia. Si no te dejan quieto, Llamas errantes es tu estilo.",
            },
            {
                "img": "mago_arcanista", "nombre": "Arcanista", "lema": "Cargas arcanas",
                "identidad": "Un contador que no deja de subir. Cada hechizo arcano te da una <b>Carga Arcana</b> (hasta cuatro) y cada carga hace que la <b>Descarga Arcana</b> pegue más… y cueste más maná. Si te dejan lanzar en cadena, cada golpe es peor que el anterior.",
                "juego": [
                    "Encadena <b>Descarga Arcana</b> para subir hasta cuatro cargas.",
                    "Con cuatro cargas, suelta <b>Misiles arcanos</b>: es tu golpe final.",
                    "Si tienes que moverte, usa <b>Esfera Ígnea</b> o gasta las cargas con <b>Nova prismática</b>, que es instantánea.",
                    "Cuando el maná baje, busca un respiro y canaliza <b>Trance reparador</b>.",
                ],
                "hechizos": [
                    ("Descarga Arcana", "Sustituye a Descarga de escarcha", "Dos segundos de preparación y sin espera: encadénala. Cada vez más fuerte con tus cargas."),
                    ("Trance reparador", "Apoyo", "Canalizas cuatro segundos y recuperas vida y maná. Moverte lo cancela."),
                    ("Nova prismática", "Hechizo del camino", "Instantánea: gasta las cargas en un estallido."),
                    ("Cañón de Cristal", "Elige estilo", "Quieto, tus hechizos pegan cada vez más. Excluye Deriva arcana."),
                    ("Deriva arcana", "Elige estilo", "Lanzas la Descarga y los Misiles en movimiento, a cambio de más maná. Excluye Cañón de Cristal."),
                    ("Misiles arcanos", "Talento final", "Cinco misiles seguidos; con cuatro cargas hacen mucho más daño."),
                ],
                "arena": "Necesitas tiempo para subir las cargas, y todos lo saben. Abre con Polimorfia para ganar esos segundos y ten el Cortahechizos listo. Tu Descarga ya no frena, así que el Escudo de maná y la Deriva arcana te mantienen vivo. Vigila el maná: con muchas cargas, cada Descarga cuesta bastante más.",
            },
            {
                "img": "mago_escarcha", "nombre": "Escarcha", "lema": "Hielo y control",
                "identidad": "El camino del control. Ralentiza, congela y castiga: tus hechizos de hielo tienen más opciones de crítico contra enemigos congelados y la <b>Pica glacial</b> les hace la mitad más de daño. Es el Mago más seguro y el favorito para la arena.",
                "juego": [
                    "Mantén al rival frenado con <b>Descarga de escarcha</b>: con <b>Mordedura de escarcha</b>, a veces incluso lo congela.",
                    "Cuando se acerque, <b>Nova de escarcha</b> lo congela en el sitio: aléjate.",
                    "Contra un congelado, <b>Pica glacial</b> una y otra vez.",
                    "<b>Égida de escarcha</b> antes de recibir: absorbe daño y frena a quien te pegue de cerca.",
                    "Cierra con <b>Congelación profunda</b>: daña y aturde tres segundos.",
                ],
                "hechizos": [
                    ("Pica glacial", "Sustituye a Esfera Ígnea", "Instantánea; más fuerte contra enemigos congelados."),
                    ("Égida de escarcha", "Sustituye a Escudo de maná", "Escudo de hielo que absorbe sin gastarte el maná y ralentiza a quien te golpea de cerca."),
                    ("Nova de escarcha", "Apoyo", "Congela a los enemigos cercanos."),
                    ("Cono de escarcha", "Hechizo del camino", "Ráfaga en abanico que daña y frena mucho."),
                    ("Congelación profunda", "Talento final", "Daña y aturde tres segundos; además, a veces tu Pica trata al rival como congelado."),
                ],
                "arena": "Juega con la distancia: congela, retrocede, castiga. No rompas tu propia Nova con hechizos flojos; el hielo se quiebra con el daño acumulado, así que cada golpe tiene que contar.",
            },
        ],
        "empezar": [
            "Colócate lejos antes de empezar: cada metro es un segundo de ventaja.",
            "Si te mueves, el hechizo se cancela. Para moverte usa los instantáneos.",
            "<b>Destello</b> es tu vida: no lo gastes para llegar antes a un sitio.",
            "<b>Polimorfia</b> sirve para respirar: transforma al rival y recupera, pero recuerda que cualquier daño lo despierta.",
            "Cada golpe que recibes retrasa un poco tu hechizo. Si te están pegando, no insistas con uno largo.",
        ],
        "pvp": [
            "<b>Contra el Guerrero:</b> todo consiste en que no llegue. Frénalo, apártalo cuando cargue y guarda Destello para cuando te ponga su Corte de Tendón.",
            "<b>Contra el Cazador:</b> usa los pilares. Él dispara mejor a campo abierto; tú puedes preparar el hechizo y asomarte a soltarlo.",
            "<b>Contra otro Mago:</b> gana quien mejor corta. Un Cortahechizos al hechizo principal del rival lo deja mudo de esa magia unos segundos. Y si se pone un escudo, Hurto arcano: ahora es tuyo.",
            "Cuidado con el Reflejo de acero de cualquier Guerrero con escudo: te devuelve tu propio hechizo.",
        ],
        "paraquien": "Para quien disfruta pensando un paso por delante. Pide más atención que el Guerrero, pero recompensa cada buena decisión. Si te gusta controlar la pelea, elige Escarcha; si te gusta ver números grandes, Arcanista o Piromante. Y recuerda: el maná manda.",
    },
    {
        "slug": "cazador", "nombre": "Cazador", "pill": "cza", "tipo": "Arco y mascota",
        "foto": "/assets/img/juego/clase-cazador.webp?v=4", "fondo": "/assets/img/juego/fondo-cazador.webp?v=4",
        "accion": ("/assets/img/juego/accion-cazador.webp?v=4", "Un cazador dispara su arco junto a su mascota", 1600, 900),
        "lema": "Arco, trampas y una bestia fiel. Golpea desde lejos, nunca se queda quieto y nunca pelea solo.",
        "stats": [("Recurso", "Concentración"), ("Armadura", "mallas"), ("Alcance", "a distancia"), ("Dificultad", "media")],
        "papel": [
            "El Cazador ataca con su arco desde lejos y casi todo lo que hace puede hacerlo en movimiento (salvo los disparos apuntados, como el Tiro Preciso). Es la clase más móvil: dispara, se aparta, frena al rival y vuelve a disparar.",
            "Su recurso es la <b>Concentración</b>: empieza llena y se recupera sola con el tiempo. No hay que guardarla, pero tampoco se puede gastar toda de golpe.",
            "Y no va solo. Al empezar su aventura <b>doma a su primera mascota</b>, que pelea a su lado, tiene su propio árbol de talentos y hasta su propio nombre.",
            "Su punto débil son las distancias cortas: tiene un punto ciego justo delante, y con un enemigo pegado no puede disparar casi nada. Por eso el Salto evasivo y el Disparo lastre valen oro.",
        ],
        "base": [
            ("Tiro Preciso", "Disparo fuerte", "Disparo apuntado con dos segundos de preparación."),
            ("Tiro Ligero", "Disparo rápido", "Instantáneo y en movimiento: tu disparo para no parar."),
            ("Marca de presa", "Marcar", "Señalas al objetivo: recibe algo más de daño de todos, no solo tuyo."),
            ("Disparo lastre", "Frenar", "Ralentiza al objetivo a la mitad unos segundos."),
            ("Salto evasivo", "Escape", "Un salto hacia atrás para recuperar la distancia."),
            ("Tiro de contención", "Cortar hechizos", "Un disparo a las manos que interrumpe el hechizo y bloquea esa magia unos segundos."),
            ("Flecha quebrantahechizos", "Romper mejoras", "Destruye una mejora mágica del objetivo, al azar."),
        ],
        "extra": {
            "titulo": "Mascotas",
            "texto": [
                "Hay cuatro familias: <b>Zorro</b>, <b>Lobo</b>, <b>Águila</b> y <b>Quimera</b>. Cada una tiene sus talentos y un ataque especial. Tu primera compañera la consigues en una misión, ganándote la confianza de una bestia salvaje.",
                "En el <b>establo</b> puedes guardar varias mascotas (hasta cuatro) y cambiar de compañera cuando quieras. Para domar una nueva, primero deja la tuya en el establo. Y con el <b>Silbato del establo</b> lo abres durante un minuto estés donde estés.",
            ],
        },
        "caminos": [
            {
                "img": "cazador_francotirador", "nombre": "Puntería", "lema": "Marca, carga y remata",
                "identidad": "Disparos pesados y remates de precisión. Marcas a la presa, tensas el arco con calma y sueltas el <b>Tiro Tenso</b>, el flechazo más bestia del Cazador. Cuanto más lejos y más quieto estés, más pegas; y tus críticos dejan al rival sangrando.",
                "juego": [
                    "Abre con <b>Marca de presa</b>: todo lo que venga después pega más.",
                    "<b>Tiro Tenso</b> cuando el rival esté lejos o controlado: tarda, pero se nota.",
                    "<b>Tiro Ligero</b> entre medias, cada vez que esté listo.",
                    "<b>Disparo silenciador</b> cuando el rival prepare un hechizo.",
                    "Con el rival a un tercio de vida, <b>Disparo letal</b>: hace el doble.",
                ],
                "hechizos": [
                    ("Tiro Tenso", "Sustituye a Tiro Preciso", "Tres segundos de preparación, un daño enorme y un sangrado de regalo."),
                    ("Disparo dispersor", "Apoyo", "A corta distancia, desorienta al rival cuatro segundos; el daño lo despierta."),
                    ("Disparo silenciador", "Sustituye a Tiro de contención", "Daña, interrumpe el hechizo y silencia tres segundos."),
                    ("Disparo letal", "Talento final", "Remate: daño doble contra rivales con poca vida. Además, tu Tiro Tenso sale antes contra presas marcadas."),
                ],
                "arena": "Eres el terror de los magos: el Disparo silenciador les corta el hechizo y los deja mudos. Busca sitios desde donde puedas quedarte quieto: el Tiro Tenso tiene preparación y moverte lo cancela. El Disparo dispersor te regala justo ese rato.",
            },
            {
                "img": "cazador_acechador", "nombre": "Supervivencia", "lema": "Trampas, venenos y control",
                "identidad": "El suelo es tuyo. Siembras abrojos, cepos y minas, y tus disparos acumulan <b>Toxina</b> hasta cinco cargas. El rival tiene que elegir entre quedarse quieto y envenenarse o moverse y pisar algo peor.",
                "juego": [
                    "<b>Dardo venenoso</b> para abrir: dos cargas de Toxina y el rival se cura menos.",
                    "Sube la Toxina a cinco con <b>Tiro Ligero</b> y tus disparos automáticos.",
                    "<b>Abrojos de hierro</b> a tus pies cuando vengan a por ti: frenan muchísimo.",
                    "<b>Cepo de escarcha</b> para dejar a uno fuera de juego un buen rato.",
                    "<b>Mina ígnea</b> donde vaya a pisar, y <b>Bengala cegadora</b> para recolocarte.",
                ],
                "hechizos": [
                    ("Dardo venenoso", "Sustituye a Tiro Preciso", "Instantáneo y en movimiento: daño de Naturaleza, dos cargas de Toxina y menos curación para el rival."),
                    ("Abrojos de hierro", "Apoyo", "Trampa de púas: daña y frena muchísimo a los enemigos que alcanza."),
                    ("Cepo de escarcha", "Apoyo", "Trampa de hielo: quien la pisa queda atrapado ocho segundos; el daño lo libera."),
                    ("Mina ígnea", "Hechizo del camino", "Trampa que estalla al pisarla, deja ardiendo a los de cerca y descubre a los escondidos."),
                    ("Bengala cegadora", "Talento final", "Desorienta al objetivo y a los que tenga cerca; además, tus trampas caen bajo tu objetivo y se arman antes."),
                ],
                "arena": "No necesitas quedarte quieto: todo tu juego funciona corriendo, y un pícaro escondido odia tus minas y tu bengala. Recuerda que tu propio veneno despierta al rival atrapado o desorientado: decide si quieres control o daño.",
            },
            {
                "img": "cazador_merodeador", "nombre": "Bestias", "lema": "La manada es el arma",
                "identidad": "El camino de las bestias: aquí <b>tu mascota es el arma</b>. Hace muchísimo más daño, aguanta más y recibe órdenes directas. Tú la diriges, envenenas al rival y la mantienes sobre su presa.",
                "juego": [
                    "<b>Picadura de sierpe</b> para dejar el veneno puesto: con <b>Golpes de cobra</b>, tu mascota hace más críticos contra quien lo lleva.",
                    "<b>Orden de caza</b> cada vez que esté lista: tu mascota salta sobre el objetivo.",
                    "<b>Disparo firme</b> para recuperar Concentración entre órdenes.",
                    "<b>Intimidación</b> para que la mascota lo embista y lo aturda tres segundos.",
                    "<b>Furia de la manada</b> en el momento clave: diez segundos de mascota desatada.",
                ],
                "hechizos": [
                    ("Disparo firme", "Sustituye a Tiro Preciso", "Disparo corto, sin coste y sin espera, que te devuelve Concentración."),
                    ("Picadura de sierpe", "Apoyo", "Veneno de quince segundos, instantáneo y en movimiento."),
                    ("Intimidación", "Apoyo", "La mascota embiste y aturde tres segundos."),
                    ("Orden de caza", "Hechizo del camino", "Tu mascota se lanza contra el objetivo. Instantánea y en movimiento."),
                    ("Furia de la manada", "Talento final", "Diez segundos en los que la mascota pega mucho más, corre más y no hay quien la controle. Además, gana cuatro puntos de talento."),
                ],
                "arena": "El rival tiene que elegir: o va a por ti o va a por tu mascota, y en los dos casos la otra mitad le sigue pegando. Es el camino más cómodo para jugar en móvil: casi todo es instantáneo. Cuida a tu compañera: sin ella pierdes medio personaje.",
            },
        ],
        "empezar": [
            "Tu primera misión de clase te lleva a domar una bestia: hazla cuanto antes.",
            "Mantén la distancia: ni tan lejos que no llegues, ni tan cerca que no puedas disparar.",
            "<b>Tiro Ligero</b> se lanza corriendo: no dejes de moverte por usarlo.",
            "<b>Salto evasivo</b> salta hacia atrás: mira hacia el enemigo antes de pulsarlo.",
            "Ponle nombre a tu mascota y gasta sus puntos de talento: también sube contigo.",
        ],
        "pvp": [
            "<b>Contra el Guerrero:</b> es tu rival favorito si no te alcanza. Salto evasivo cuando cargue, Disparo lastre después, y sigue disparando mientras se acerca.",
            "<b>Contra el Mago:</b> es una carrera. Córtale el hechizo con el Tiro de contención, rómpele el escudo con la Flecha quebrantahechizos y no te quedes quieto frente a él: cuando te congele, tu mascota sigue pegando.",
            "<b>Contra otro Cazador:</b> su mascota es medio rival. Contrólala o aléjate de ella antes de centrarte en el dueño.",
            "Las trampas tardan un instante en armarse: ponlas donde el rival va a pasar, no donde ya está.",
        ],
        "paraquien": "Para quien no quiere estarse quieto y disfruta teniendo un compañero. Es muy agradecido en móvil y para jugar solo por el mundo, porque la mascota recibe los golpes por ti. Si te gustan los animales, el camino de las Bestias es obligatorio; si prefieres un solo flechazo perfecto, Puntería; si disfrutas viendo a otros pisar donde no debían, Supervivencia.",
    },
    {
        "slug": "picaro", "nombre": "Pícaro", "pill": "pic", "tipo": "Sigilo y dagas",
        "foto": "/assets/img/juego/clase-picaro.webp?v=4", "fondo": "/assets/img/juego/fondo-picaro.webp?v=4",
        "accion": ("/assets/img/juego/accion-picaro.webp?v=4", "Un pícaro ataca con sus dagas en la plaza de Ellandor", 1600, 900),
        "lema": "Sombras, dagas y veneno. Aparece por la espalda, aturde, remata con sus puntos de combo y desaparece.",
        "stats": [("Recurso", "Vigor"), ("Armadura", "cuero"), ("Alcance", "cuerpo a cuerpo"), ("Dificultad", "alta")],
        "papel": [
            "El Pícaro pelea con dos dagas y gana por sorpresa. Se oculta en la <b>Penumbra</b>, se acerca sin que lo vean y abre la pelea con un golpe que el rival no esperaba. Es la clase del control y del remate.",
            "Su recurso es el <b>Vigor</b>: se llena solo, también en combate, y cada golpe gasta un poco. Casi todos sus golpes dan <b>puntos de combo</b> (hasta cinco); un remate los gasta todos y pega más cuantos más lleves. Fuera de combate se pierden a los 30 segundos.",
            "Lleva armadura de cuero y la daga de la mano izquierda ocupa su ranura de clase. Aguanta menos que un Guerrero, así que vive de no recibir golpes: esquiva, aturde y se esfuma.",
            "Solo pueden ser pícaros los humanos, los elfos, los no muertos, los umbríos y los Itches. Es la clase más exigente de aprender, pero la que más premia el buen momento.",
        ],
        "base": [
            ("Corte traicionero", "Golpe principal", "Cuchillada rápida que te da un punto de combo."),
            ("Golpe de gracia", "Remate", "Gasta todos tus puntos de combo: cuantos más, más daño."),
            ("Penumbra", "Sigilo", "Te ocultas en las sombras. Te mueves más despacio, y recibir daño o atacar te descubre. Solo fuera de combate."),
            ("Acecho mortal", "Apertura", "Desde la Penumbra y por la espalda: un golpe enorme y dos puntos de combo."),
            ("Riñonada", "Remate que aturde", "Aturde más tiempo cuantos más puntos de combo gastes."),
            ("Aporrear", "Control", "Desde la Penumbra dejas inconsciente a alguien que no está en combate. Cualquier daño lo despierta."),
            ("Talonazo", "Cortar hechizos", "Una patada que interrumpe el hechizo y bloquea esa magia unos segundos."),
            ("Huida veloz", "Escape", "Corres mucho más rápido unos segundos sin romper la Penumbra."),
            ("Corte quebrantamagia", "Romper mejoras", "Un tajo que destruye una mejora mágica del rival, al azar."),
            ("Manto de sombras", "Contra la magia", "Te quitas los males mágicos y la magia no te toca durante tres segundos."),
        ],
        "extra": {
            "titulo": "Venenos",
            "texto": [
                "Las dagas no envenenan solas: tú <b>aplicas el veneno</b> a cada daga antes de pelear. Hay cinco venenos: <b>fulminante</b> (daño al instante), <b>hiel negra</b> (daño que se acumula), <b>plomo</b> (frena), <b>llaga</b> (el rival se cura menos) y <b>sopor</b> (sus hechizos tardan más). Cada uno tiene tres niveles según el tuyo.",
                "Al usar una dosis, el juego te pregunta en qué daga la quieres. Dura media hora de juego y no se pierde al morir. Con el ataque automático y los golpes de las dos dagas, los dos venenos pueden saltar.",
                "Para conseguir más, habla con <b>Sabina Zarzanegra</b>, en la guarida de pícaros del Barrio del Camino Real: su primera misión te enseña a reconocer las plantas y a prepararlas.",
            ],
        },
        "caminos": [
            {
                "img": "picaro_bandido", "nombre": "Sutileza", "lema": "Sombras y sorpresa",
                "identidad": "El camino del sigilo y el control, pensado para el combate entre jugadores. Abres desde la Penumbra con un aturdimiento, la <b>Ventaja de la sombra</b> hace que pegues más durante unos segundos, encadenas la <b>Riñonada</b> y, si algo sale mal, desapareces y vuelves a empezar.",
                "juego": [
                    "Entra en Penumbra y abre con <b>Golpe sucio</b>: aturde tres segundos y da dos puntos de combo.",
                    "<b>Corte sangrante</b> para dejar al rival más vulnerable mientras no puede responder.",
                    "Con los puntos que tengas, <b>Riñonada</b>: otro aturdimiento, más largo cuantos más puntos gastes.",
                    "<b>Paso fantasma</b> para aparecer a la espalda del rival y pegar más fuerte con el siguiente golpe.",
                    "<b>Velo de humo</b> si te acorralan, o <b>Telón de sombras</b> para volver a abrir sin esconderte.",
                ],
                "hechizos": [
                    ("Velo de humo", "Apoyo", "Te libras de ralentizaciones y enraizamientos y vuelves a la Penumbra, incluso en combate."),
                    ("Golpe sucio", "Apoyo", "Desde la Penumbra: aturdes tres segundos y ganas dos puntos de combo."),
                    ("Corte sangrante", "Sustituye a Corte traicionero", "Corte profundo que deja al rival más vulnerable durante quince segundos."),
                    ("Paso fantasma", "Hechizo del camino", "Apareces a la espalda de un enemigo lejano; tu siguiente golpe pega más fuerte."),
                    ("Telón de sombras", "Talento final", "Durante seis segundos usas tus golpes de apertura sin Penumbra y sin ir a la espalda."),
                ],
                "arena": "Es el camino más letal en duelo, pero el más delicado: cada aturdimiento sirve para una sola combinación. Mide bien tus puntos de combo y guarda el Velo de humo para cuando te encierren, no para empezar.",
            },
            {
                "img": "picaro_dagas", "nombre": "Combate", "lema": "Acero constante",
                "identidad": "Golpe directo, sin trucos raros. Sumas puntos de combo y rematas con la <b>Estocada final</b>, que no se puede esquivar ni parar. Cada remate acelera tus dagas un buen rato sin que tengas que pulsar nada más.",
                "juego": [
                    "Sube puntos de combo con <b>Corte traicionero</b> y deja que las dagas trabajen solas.",
                    "Con cinco puntos, <b>Estocada final</b>: pega fuerte y mantiene la velocidad.",
                    "<b>Lluvia de cuchillos</b> cuando te rodeen.",
                    "<b>Danza esquiva</b> cuando el rival vaya a soltar lo gordo; <b>Vendaval de acero</b> para el último empujón.",
                ],
                "hechizos": [
                    ("Estocada final", "Sustituye a Golpe de gracia", "Remate que no se puede esquivar ni parar."),
                    ("Lluvia de cuchillos", "Apoyo", "Cuchillos a tu alrededor; cada enemigo puede recibir el veneno de tus dos dagas."),
                    ("Danza esquiva", "Apoyo", "Mucha más probabilidad de esquivar durante diez segundos."),
                    ("Vendaval de acero", "Hechizo del camino", "Quince segundos más rápido y con Vigor extra."),
                    ("Acero incansable", "Talento final", "Gastar Vigor acorta la espera del Vendaval de acero, y tus remates pegan más."),
                ],
                "arena": "Es el Pícaro que menos depende de esconderse. Guarda la Danza esquiva para la ráfaga de un rival cuerpo a cuerpo y coge la <b>Patada certera</b> contra lanzadores: tu Talonazo, además de cortar, los deja mudos.",
            },
            {
                "img": "picaro_venenoso", "nombre": "Venenoso", "lema": "Venenos y molestia",
                "identidad": "El camino de los venenos. Tus dagas los sueltan con más frecuencia, la <b>hiel negra</b> se acumula y duele más, y tu remate <b>Descarga de hiel</b> pega con más fuerza cuantas más cargas lleve el rival. Y mientras tanto, molestas muchísimo.",
                "juego": [
                    "Aplica un veneno a cada daga: <b>hiel negra</b> o <b>plomo</b> en una, <b>llaga</b> o <b>sopor</b> en la otra.",
                    "Abre con el <b>Lazo estrangulador</b> desde la Penumbra: el rival sangra y se queda mudo.",
                    "<b>Doble aguijón</b> para sumar puntos de combo de dos en dos y tirar el veneno de las dos dagas.",
                    "Remata con <b>Descarga de hiel</b> cuando el veneno ya se haya acumulado.",
                    "<b>Polvo cegador</b> para ganar tiempo cuando lo necesites.",
                ],
                "hechizos": [
                    ("Doble aguijón", "Sustituye a Corte traicionero", "Dos puñaladas a la vez y dos puntos de combo; puede soltar el veneno de las dos dagas."),
                    ("Polvo cegador", "Apoyo", "Desorienta al rival ocho segundos; el daño lo despierta."),
                    ("Lazo estrangulador", "Apoyo", "Desde la Penumbra y por la espalda: sangrado largo, silencio de tres segundos y un punto de combo."),
                    ("Descarga de hiel", "Sustituye a Golpe de gracia", "Remate de Naturaleza; pega más por cada carga de hiel negra."),
                    ("Corazón de víbora", "Talento final", "Tras cada Descarga de hiel, tus venenos saltan mucho más a menudo unos segundos. Además, la hiel negra duele más."),
                ],
                "arena": "Tu daño es lento al empezar y constante al final. Elige el veneno según el rival: llaga contra los que se curan, sopor contra los que lanzan hechizos, plomo contra los que corren. Ojo: tus venenos también despiertan a quien has cegado.",
            },
        ],
        "empezar": [
            "Entra en Penumbra antes de acercarte a un enemigo: solo te ve a muy poca distancia, y por la espalda aún menos.",
            "Ataca desde atrás cuando puedas: el Acecho mortal lo exige.",
            "Construye puntos de combo con tus golpes y gástalos en un remate; no los acumules sin rumbo.",
            "No olvides aplicar veneno a las dos dagas antes de pelear. Ve a ver a Sabina Zarzanegra.",
            "Fuera de combate los puntos de combo se pierden a los 30 segundos: no los guardes para luego.",
        ],
        "pvp": [
            "<b>Contra el Guerrero:</b> no te quedes pegado cambiando golpes: ahí gana él. Aturde, pega y aléjate con la Huida veloz hasta la siguiente ronda.",
            "<b>Contra el Mago:</b> tu mejor amiga es la espalda. Acércate por sorpresa, corta su hechizo con el Talonazo y guarda el Manto de sombras para su golpe gordo.",
            "<b>Contra el Cazador:</b> sus trampas te esperan en el suelo, y alguna te descubre. Entra rápido y no pises donde no veas.",
            "<b>Contra otro Pícaro:</b> gana quien aturda primero. Guarda tu Riñonada para ese momento.",
            "El control repetido dura cada vez menos: dos aturdimientos seguidos valen menos que uno ahora y otro más tarde.",
        ],
        "paraquien": "Para quien disfruta eligiendo el momento exacto. Es la clase más difícil de dominar, pero cada emboscada que sale bien se siente enorme. Si te gusta ir por la sombra, Sutileza; si prefieres el acero y el cara a cara, Combate; si te atraen los venenos, Venenoso.",
    },
    {
        "slug": "brujo", "nombre": "Brujo", "pill": "bru", "tipo": "Males y demonios",
        "foto": "/assets/img/juego/clase-brujo.webp?v=3", "fondo": "/assets/img/juego/fondo-brujo.webp?v=3",
        "accion": ("/assets/img/juego/accion-brujo.webp?v=3", "Un brujo pelea junto a su demonio contra un druida en forma de gato", 1600, 900),
        "lema": "Males que consumen, fuego vil y un demonio a su lado. Se queda lejos y deja que el daño haga el trabajo.",
        "stats": [("Recurso", "Maná"), ("Armadura", "tela"), ("Alcance", "a distancia"), ("Dificultad", "media")],
        "papel": [
            "El Brujo castiga desde lejos con fuego y males que van consumiendo al rival, y pelea junto a un demonio que invoca. Lleva tela, así que es frágil: su defensa es la distancia, el miedo y su demonio.",
            "Su recurso es el <b>Maná</b>, que en combate se recupera muy despacio. Para no quedarse seco tiene la <b>Transfusión</b>, que convierte parte de su vida en maná, y la <b>Energía vil</b>.",
            "La <b>Energía vil</b> son hasta tres cargas. Fuera de combate se rellenan solas, y en combate vuelve una cuando muere un enemigo que llevaba un mal tuyo. Gastar una con <b>Desatar energía vil</b> te da una Descarga oscura instantánea o un demonio invocado sin esperas, y tu camino puede sumar más hechizos a la lista.",
            "Solo pueden ser brujos los humanos, los elfos, los no muertos y los umbríos.",
        ],
        "base": [
            ("Descarga oscura", "Hechizo principal", "Descarga de sombra con dos segundos y medio de preparación."),
            ("Inmolar", "Quemadura", "Prendes fuego al objetivo: daño ahora y más durante quince segundos."),
            ("Pavor", "Control", "El objetivo huye aterrado unos segundos; el daño acumulado lo rompe."),
            ("Transfusión", "Maná", "Conviertes parte de tu vida en maná, sin dejarte nunca a cero."),
            ("Desatar energía vil", "Energía vil", "Gastas una carga y tu siguiente Descarga oscura o tu demonio salen al instante."),
            ("Invocar demonio", "Invocación", "Llamas al demonio que elijas. Tarda seis segundos, o nada con Energía desatada."),
            ("Ofrenda vital", "Curar al demonio", "Canalizas cinco segundos y tu demonio recupera vida."),
            ("Mordaza umbría", "Cortar hechizos", "Interrumpe el hechizo del rival y le bloquea esa magia unos segundos."),
            ("Maldición de lenguas", "Molestar", "Los hechizos del objetivo tardan más en salir."),
        ],
        "extra": {
            "titulo": "Demonios",
            "texto": [
                "Hay cuatro demonios. El <b>Duende vil</b> es pequeño, rápido y lanza bolas viles. El <b>Coloso oscuro</b> es el tanque: provoca a los monstruos y se sacrifica por ti. La <b>Seductriz</b> controla con su látigo y su embeleso. El <b>Campeón abisal</b> es el demonio guerrero y solo lo invoca quien llega al final del camino del Invocador.",
                "Los tres primeros se consiguen con misiones de pacto a lo largo de tus primeros niveles. Cada demonio tiene sus propios golpes y un ataque especial final, y pelea a tu lado mientras tú lanzas.",
            ],
        },
        "caminos": [
            {
                "img": "brujo_devastacion", "nombre": "Devastación", "lema": "Fuego vil y ruina",
                "identidad": "Golpe directo y ráfaga. Prendes al rival con <b>Inmolar</b>, lo castigas con <b>Incinerar</b>, que pega más a quien ya arde, y lo rematas con la <b>Descarga del caos</b>, que atraviesa los escudos como si no estuvieran.",
                "juego": [
                    "Abre con <b>Inmolar</b> y deja que arda.",
                    "<b>Incinerar</b> sobre quien arde: pega bastante más fuerte.",
                    "Si un crítico te da <b>Llama súbita</b>, tu siguiente Incinerar sale al instante.",
                    "<b>Descarga del caos</b> cada vez que esté lista, sobre todo contra quien se proteja con escudos.",
                    "<b>Sacudida umbría</b> y <b>Aliento infernal</b> para quitarte de encima a quien se acerque.",
                ],
                "hechizos": [
                    ("Incinerar", "Sustituye a Descarga oscura", "Golpe de fuego vil, más fuerte contra quien lleva tu Inmolar."),
                    ("Aliento infernal", "Apoyo", "Fuego en abanico: daña, quema y frena a la mitad."),
                    ("Sacudida umbría", "Apoyo", "Onda de sombra que daña y aturde a los enemigos cercanos."),
                    ("Descarga del caos", "Hechizo del camino", "Descarga enorme que atraviesa los escudos."),
                    ("Ruina absoluta", "Talento final", "La Descarga del caos es siempre crítica, y matar con ella o con Incinerar te devuelve una carga de Energía vil."),
                ],
                "arena": "El más directo de los tres: mucho daño en poco tiempo. Con <b>Llama desatada</b>, el hechizo que gasta tu Energía desatada es crítico seguro: guárdalo para el momento bueno. Cuida el maná y ten la Sacudida umbría a mano.",
            },
            {
                "img": "brujo_agonia", "nombre": "Agonía", "lema": "Males y drenajes",
                "identidad": "Muchos males a la vez. La <b>Maldición de tormento</b>, la <b>Podredumbre</b> y la <b>Plaga inestable</b> consumen al rival mientras <b>Drenar vida</b> te cura. Es el Brujo que aguanta: cuanto más dura la pelea, peor lo pasa el otro.",
                "juego": [
                    "Pon <b>Maldición de tormento</b> y <b>Podredumbre</b> de entrada: las dos en movimiento.",
                    "<b>Plaga inestable</b> sobre el objetivo: quien la quite sufre daño y se queda mudo.",
                    "<b>Drenar vida</b> mientras los males trabajan: tú te curas.",
                    "<b>Pavor</b> y <b>Alarido de espanto</b> para ganar tiempo: con <b>Terror tenaz</b>, tus miedos aguantan mucho mejor tus propios males.",
                ],
                "hechizos": [
                    ("Maldición de tormento", "Sustituye a Inmolar", "Maldición instantánea y larga: veinticuatro segundos de daño de sombra."),
                    ("Podredumbre", "Apoyo", "Mal instantáneo que además reduce las curaciones del objetivo."),
                    ("Drenar vida", "Apoyo", "Canalizas cinco segundos: dañas al rival y te curas."),
                    ("Alarido de espanto", "Apoyo", "Los enemigos cercanos huyen espantados unos segundos."),
                    ("Plaga inestable", "Hechizo del camino", "Mal que castiga a quien intente disiparlo."),
                    ("Agonía perpetua", "Talento final", "Tus tres males pueden hacer crítico, y Drenar vida pega más a quien lleva tu Plaga."),
                ],
                "arena": "Aguanta muy bien el combate largo y se cura mientras pega. Si el rival tiene disipaciones, la Plaga inestable las castiga. Con <b>Plaga desatada</b>, tu Energía desatada pone dos males de un golpe o una Plaga al instante.",
            },
            {
                "img": "brujo_invocador", "nombre": "Invocador", "lema": "Pactos y demonios",
                "identidad": "Mitad demonio, mitad Brujo. Tu demonio pega más, tú lo acompañas con el <b>Fuego vil</b> y eliges un solo pacto: compartir con él el daño que recibes o sacrificarlo a cambio de algo mejor. Y en el momento clave, la <b>Metamorfosis demoníaca</b> convierte en demonio también al dueño.",
                "juego": [
                    "Invoca a tu demonio antes de la pelea y, si ese es tu pacto, activa el <b>Lazo de sangre</b>.",
                    "Lanza <b>Fuego vil</b> y <b>Descarga oscura</b> mientras tu demonio pega.",
                    "<b>Metamorfosis demoníaca</b> para decidir la pelea: más daño, más aguante y una barra nueva.",
                    "Ya transformado: <b>Embestida vil</b> para llegar, <b>Aura de inmolación</b> para quemar alrededor y <b>Furia del abismo</b> para lanzar sin esperas.",
                ],
                "hechizos": [
                    ("Fuego vil", "Sustituye a Inmolar", "Golpe de fuego que sigue quemando unos segundos."),
                    ("Lazo de sangre", "Elige un pacto", "Parte del daño que recibes lo recibe tu demonio en tu lugar."),
                    ("Sacrificio protector", "Elige un pacto", "Sacrificas a tu demonio y te quedas con un escudo enorme."),
                    ("Sacrificio de poder", "Elige un pacto", "Sacrificas a tu demonio y haces más daño durante veinte segundos."),
                    ("Metamorfosis demoníaca", "Hechizo del camino", "Veinte segundos en forma de demonio: más daño, más vida, recibes menos y tienes barra propia."),
                    ("Invocar Campeón abisal", "Talento final", "Sustituye a Invocar demonio: llamas al demonio guerrero de tu camino, y tu demonio pega más."),
                ],
                "arena": "Tu demonio hace de segunda mitad del personaje: cuídalo con la Ofrenda vital. Si lo matan, o si lo sacrificas tú, una carga de Energía vil te permite invocarlo otra vez al instante. La Metamorfosis tarda mucho en volver: no la gastes para abrir.",
            },
        ],
        "empezar": [
            "Consigue tu primer demonio con la misión de pacto: es lo que más cambia tu forma de pelear.",
            "Invoca a tu demonio antes de la pelea: tarda seis segundos en llegar, y los golpes lo retrasan aún más.",
            "No gastes todo el maná: en combate casi no vuelve. Usa Transfusión si te quedas sin él.",
            "Guarda una carga de Energía vil por si tu demonio muere y tienes que invocarlo en plena pelea.",
            "Empieza con <b>Inmolar</b> y lanza la Descarga oscura mientras arde.",
        ],
        "pvp": [
            "<b>Contra el Guerrero:</b> todo consiste en que no llegue. Pavor lo manda lejos, pero su Ira inquebrantable lo rompe: oblígalo a gastarla antes de confiarte.",
            "<b>Contra el Mago:</b> Maldición de lenguas para que todo le tarde más y Mordaza umbría para su hechizo largo. Tu demonio, mientras, encima.",
            "<b>Contra el Pícaro:</b> en cuanto te ataque, apártalo con lo que dé tu camino: Sacudida umbría o Alarido de espanto. Tu demonio es un buen señuelo.",
            "<b>Contra el Druida:</b> sabe quitarse las maldiciones. Ponle las tuyas justo después de que use Purificar.",
            "El miedo repetido dura cada vez menos: úsalo para ganar tiempo, no como remate.",
        ],
        "paraquien": "Para quien disfruta combinando males y dejando que el daño trabaje solo. Pide cuidar el maná y a tu demonio, pero tiene un juego muy completo: control, curación y un compañero fiel. Si te gusta el fuego, Devastación; si prefieres el goteo y la curación, Agonía; si lo tuyo es el demonio, Invocador.",
    },
    {
        "slug": "druida", "nombre": "Druida", "pill": "dru", "tipo": "Cambia de forma",
        "foto": "/assets/img/juego/clase-druida.webp?v=4", "fondo": "/assets/img/juego/fondo-druida.webp?v=4",
        "accion": ("/assets/img/juego/accion-druida.webp?v=4", "Un druida se transforma en oso en mitad del bosque", 1600, 900),
        "lema": "Lechuza, gato montés u oso: la forma que necesite la pelea. El bosque lo cuida y él cuida del bosque.",
        "stats": [("Recurso", "Maná y formas"), ("Armadura", "cuero"), ("Alcance", "según la forma"), ("Dificultad", "alta")],
        "papel": [
            "El Druida es la única clase que vive de <b>cambiar de forma</b>. Según la pelea, es un lanzador a distancia con forma de lechuza, un felino de sigilo y sangrados, o un oso enorme que aguanta golpes. Cada camino de talentos corresponde a una de esas tres.",
            "Cada forma de combate tiene <b>su propia barra de hechizos</b>, y cambiar de forma te libra de ralentizaciones e inmovilizaciones. En forma natural curas y lanzas hechizos de la naturaleza; en gato juegas con Vigor y puntos de combo, y en oso con Furia.",
            "Solo pueden ser druidas los elfos y los umbríos. Lleva cuero y se vale de armas ligeras.",
            "Su curación es solo un apoyo: sirve para ti y para un aliado, y quien quiera algo más tiene la <b>Senda del rocío</b> en el camino de la Lechuza. El Druida no es un sanador.",
        ],
        "base": [
            ("Rayo silvestre", "Hechizo principal", "Rayo del bosque con dos segundos de preparación. En forma natural o de lechuza."),
            ("Marca de luna", "Instantáneo", "La luz de luna daña al objetivo ahora y con el tiempo. Se lanza en movimiento."),
            ("Zarzas apresadoras", "Control", "Las zarzas inmovilizan al objetivo unos segundos; el daño acumulado las rompe."),
            ("Renuevo", "Curación en el tiempo", "Tú o un aliado recuperáis vida poco a poco. Solo en forma natural."),
            ("Purificar", "Limpieza", "Quita todos los venenos y maldiciones de ti o de un aliado."),
            ("Corteza férrea", "Defensa", "Recibes menos daño unos segundos, en cualquier forma y aunque estés aturdido."),
            ("Espina acalladora", "Cortar hechizos", "Interrumpe el hechizo y bloquea esa magia unos segundos, en cualquier forma."),
            ("Salto del acecho", "Apertura del gato", "Desde el sigilo: derribas al rival, lo aturdes tres segundos y lo dejas sangrando."),
            ("Lamer heridas", "Curación del oso", "Conviertes tu Furia en vida. También aturdido."),
        ],
        "extra": {
            "titulo": "Las cinco formas",
            "texto": [
                "<b>Lechuza:</b> más armadura y probabilidad de crítico para ti y los que te rodean, solo hechizos de ataque. <b>Gato montés:</b> Vigor, puntos de combo, zarpazos rápidos y sigilo. <b>Oso:</b> mucha armadura y aguante, Furia y más amenaza. <b>Ciervo:</b> corres más rápido, también en combate, solo al aire libre. <b>Nutria:</b> nadas mucho más rápido.",
                "Cuatro se aprenden con misiones en el <b>Círculo de la Arboleda</b>, junto al manantial del río del bosque: primero la del oso, luego la del gato, la del ciervo y por último la de la nutria. La lechuza es distinta: la da un talento de su camino. Cada forma de combate te trae su propia barra y sus hechizos.",
            ],
        },
        "caminos": [
            {
                "img": "druida_lechuza", "nombre": "Lechuza", "lema": "Plumas y estrellas",
                "identidad": "El lanzador. Con el <b>Espíritu de la lechuza</b> tus hechizos pegan más y estás mejor protegido. Mantienes la <b>Marca de luna</b>, eliges una Senda que cambia tu forma de lanzar y, con la <b>Conjunción</b>, tus críticos encienden al sol y a la luna.",
                "juego": [
                    "Entra en lechuza y mantén la <b>Marca de luna</b> sobre el objetivo.",
                    "<b>Rayo silvestre</b>, o <b>Lanza estelar</b> si sigues la <b>Senda de las estrellas</b>, cuando puedas lanzar.",
                    "<b>Galerna</b> si te alcanzan: los empuja y los frena.",
                    "<b>Garra de zarza</b> antes de que lleguen: el primero que te golpee de cerca se queda atrapado.",
                    "<b>Cascada de astros</b> cuando prenda la Conjunción o tengas a varios encima.",
                ],
                "hechizos": [
                    ("Espíritu de la lechuza", "Apoyo", "La forma de lechuza: más armadura, más crítico para tu grupo y hechizos más fuertes."),
                    ("Garra de zarza", "Apoyo", "El primer enemigo que te golpee cuerpo a cuerpo queda atrapado tres segundos."),
                    ("Galerna", "Apoyo", "Vendaval que daña, empuja y frena."),
                    ("Senda del viento", "Elige una Senda", "Rayo silvestre se lanza en movimiento y tu Marca de luna suelta además una plaga de avispas."),
                    ("Lanza estelar", "Elige una Senda", "La de las estrellas: sustituye a Rayo silvestre. Más lenta y mucho más fuerte."),
                    ("Savia curativa", "Elige una Senda", "La del rocío: una cura directa en forma natural, a cambio de algo de daño."),
                    ("Cascada de astros", "Hechizo del camino", "Diez segundos de estrellas que caen sobre los enemigos cercanos."),
                    ("Conjunción", "Talento final", "Tus críticos encienden dos Conjunciones: una potencia tu daño en el tiempo y la otra, los críticos de tu hechizo principal."),
                ],
                "arena": "Mucho daño a distancia y varias formas de quitarte gente de encima: Galerna, Garra de zarza y Zarzas apresadoras son tu seguro. Si no te dejan plantarte, la Senda del viento; si te dejan, la de las estrellas se lo hará pagar.",
            },
            {
                "img": "druida_gato", "nombre": "Gato", "lema": "Zarpa y sombra",
                "identidad": "El felino de sigilo. Se acerca con el <b>Acecho felino</b>, abre con control o con daño, y elige estilo: desangrar al rival con <b>Fauces sangrientas</b> o rematarlo de golpe con <b>Colmillo certero</b>. El <b>Embate salvaje</b> lo lleva a su espalda.",
                "juego": [
                    "Entra en gato y activa el <b>Acecho felino</b> fuera de combate.",
                    "Abre con <b>Salto del acecho</b> si quieres control, o con <b>Asalto</b> si quieres daño.",
                    "<b>Surco sangrante</b> y <b>Mordisco feroz</b> para sumar puntos de combo.",
                    "Con cinco puntos, <b>Abrir en canal</b> si vas a sangrados o <b>Dentellada final</b> si vas a golpe limpio.",
                    "<b>Desjarretar</b> para aturdir al rival cuando intente huir.",
                ],
                "hechizos": [
                    ("Asalto", "Apoyo", "Desde el Acecho felino: saltas sobre el objetivo y lo destrozas. La apertura de daño."),
                    ("Embate salvaje", "Apoyo", "Saltas a la espalda de un enemigo y lo frenas."),
                    ("Mordisco feroz", "Sustituye a Zarpa", "Más daño, y los sangrados le hacen más daño al objetivo."),
                    ("Fauces sangrientas", "Elige estilo", "Tus sangrados duelen más y Abrir en canal puede ser crítico. Excluye Colmillo certero."),
                    ("Colmillo certero", "Elige estilo", "Dentellada final y Asalto pegan más y hacen más críticos. Excluye Fauces sangrientas."),
                    ("Desjarretar", "Hechizo del camino", "Remate que aturde más cuantos más puntos de combo gastes."),
                    ("Frenesí primigenio", "Talento final", "Te quita el miedo y tus habilidades de gato cuestan la mitad de Vigor durante quince segundos."),
                ],
                "arena": "Muy parecido al Pícaro, con la ventaja de poder cambiar de forma para escapar. Entra en sigilo, abre con el Salto del acecho y no te quedes pegado cuando se te acaben los puntos de combo.",
            },
            {
                "img": "druida_oso", "nombre": "Oso", "lema": "Pelaje y colmillo",
                "identidad": "El que aguanta. Más armadura, más vida y mucha amenaza. <b>Lamer heridas</b> convierte tu Furia en vida, la <b>Acometida ursina</b> y el <b>Topetazo</b> fijan al rival, y el <b>Aguante de la bestia</b> te salva cuando la cosa se pone fea.",
                "juego": [
                    "Entra en oso y usa el <b>Bufido desafiante</b> para que un monstruo te mire a ti.",
                    "<b>Mordisco desgarrador</b> cada vez que esté listo: mucha amenaza.",
                    "<b>Barrido de garras</b> para dañar a los que tengas delante; con <b>Rugido de la manada</b>, además pegan menos.",
                    "<b>Acometida ursina</b> para inmovilizar al rival que huye.",
                    "<b>Lamer heridas</b> con la Furia llena, y <b>Aguante de la bestia</b> cuando venga lo peor.",
                ],
                "hechizos": [
                    ("Topetazo", "Apoyo", "Aturde tres segundos e interrumpe el hechizo."),
                    ("Acometida ursina", "Apoyo", "Cargas contra un enemigo lejano, lo inmovilizas e interrumpes su hechizo."),
                    ("Mordisco desgarrador", "Sustituye a Zarpazo brutal", "Más daño; los sangrados le hacen más daño al objetivo."),
                    ("Aguante de la bestia", "Hechizo del camino", "Más vida máxima durante veinte segundos, en oso y en gato."),
                    ("Despertar del gran oso", "Talento final", "Te quita el miedo; durante quince segundos el Mordisco desgarrador no tiene espera y el Barrido pega más."),
                ],
                "arena": "No ganarás rápido, pero cuesta mucho tumbarte. Aprovecha las Zarzas apresadoras en forma natural para fijar al rival y cambia de forma si te frenan: te libra de ralentizaciones. En los duelos, Lamer heridas cura menos: no lo fíes todo a ella.",
            },
        ],
        "empezar": [
            "Haz las misiones del Círculo de la Arboleda lo antes posible: cada forma que aprendes cambia tu forma de jugar.",
            "¿Quieres ser lechuza? No hay misión: gasta tus primeros puntos de talento en su camino.",
            "Empieza en forma natural y cambia a la que necesites; vuelve a pulsar la forma para recuperar tu forma natural.",
            "Mira siempre qué barra tienes: cada forma de combate trae la suya.",
            "<b>Renuevo</b> solo se lanza en forma natural: póntelo antes de transformarte.",
            "Cambiar de forma te libra de ralentizaciones: úsalo si te frenan.",
        ],
        "pvp": [
            "<b>Contra el Guerrero:</b> en oso aguantas, en gato lo sorprendes y en lechuza lo mantienes a raya con Zarzas y Galerna.",
            "<b>Contra el Mago:</b> el gato montés es tu mejor opción: sigilo, aturdimiento y encima suyo antes de que lance. La Espina acalladora funciona en cualquier forma.",
            "<b>Contra el Pícaro o el Brujo:</b> Purificar te quita sus venenos y maldiciones de una vez. Después, oso y a aguantar.",
            "<b>Contra otro Druida:</b> gana quien cambie de forma en el momento justo. Corteza férrea te salva incluso aturdido.",
            "Cambiar de forma consume maná: no lo hagas sin parar o te quedarás sin él.",
        ],
        "paraquien": "Para quien disfruta eligiendo entre varias formas de pelear y no quiere atarse a una sola. Es una clase muy completa, pero pide conocer tres estilos a la vez. Si prefieres lanzar desde lejos, Lechuza; si te gusta aparecer por la espalda, Gato; si quieres aguantar, Oso.",
    },
]


def spells(items):
    out = ['<div class="fh-spells">']
    for nombre, etiqueta, desc in items:
        out.append(f'  <div class="fh-spell"><small>{etiqueta}</small><b>{nombre}</b><span>{desc}</span></div>')
    out.append("</div>")
    return "\n".join(out)


def lista(items):
    return '<ul class="rune">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def pagina_clase(c):
    otros = [o for o in CLASES if o["slug"] != c["slug"]]
    desc = f"Guía del {c['nombre']} de Forjaz: cómo se juega, sus tres caminos de talentos, hechizos clave y consejos para empezar y para la arena."
    p = [head(f"Guía del {c['nombre']} · Forjaz", desc, f"/clases/{c['slug']}/", c["foto"].split("?")[0])]
    stats = "".join(f'<span class="stat">{k}: <b>{v}</b></span>' for k, v in c["stats"])
    p.append(f"""<header class="fh-ghero" style="background-image:url({c['fondo']})">
  <div class="fh-ghero-in">
    <div class="crumbs"><a href="/">Inicio</a> · <a href="/clases/">Clases</a> · {c['nombre']}</div>
    <h1>{c['nombre']}</h1>
    <p>{c['lema']}</p>
    <div class="stats">{stats}</div>
    <div class="fh-gnav"><a class="btn small iron" href="#papel">Cómo se juega</a><a class="btn small iron" href="#caminos">Caminos</a><a class="btn small iron" href="#consejos">Consejos</a></div>
  </div>
</header>

<main>

<section class="sec" id="papel"><div class="wrap">
  <div class="sec-head reveal"><div class="eyebrow">Su papel</div><h2>Cómo se juega</h2><div class="orn"><b></b></div></div>
  <div class="class-top">
    <div class="portrait reveal"><img src="{c['foto']}" alt="{c['nombre']} de Forjaz" width="1024" height="1024"></div>
    <div class="frame parch reveal">
      {''.join(f'<p>{t}</p>' for t in c['papel'])}
    </div>
  </div>
  <div class="frame reveal" style="margin-top:26px">
    <h3>Lo que todo {c['nombre']} tiene</h3>
    <p>Estas habilidades son de la clase, elijas el camino que elijas. Se van aprendiendo al subir de nivel.</p>
    {spells(c['base'])}
  </div>""")
    if c.get("extra"):
        e = c["extra"]
        p.append(f"""  <div class="split rev reveal" style="margin-top:26px">
    <figure class="shot" data-gallery><img src="{c['accion'][0]}" alt="{c['accion'][1]}" loading="lazy" width="{c['accion'][2]}" height="{c['accion'][3]}"></figure>
    <div class="frame parch"><h3>{e['titulo']}</h3>{''.join(f'<p>{t}</p>' for t in e['texto'])}</div>
  </div>""")
    p.append("""</div></section>

<section class="sec" id="caminos"><div class="wrap">
  <div class="sec-head reveal"><div class="eyebrow">Talentos</div><h2>Sus tres caminos</h2><div class="orn"><b></b></div>
    <p>Los talentos empiezan en el nivel 5. En el nivel máximo, el 25, tienes 21 puntos: trece llegan al talento final de un camino y ocho quedan para probar los otros dos. Cada camino cambia hechizos de tu barra y añade otros nuevos.</p></div>""")
    for w in c["caminos"]:
        p.append(f"""  <article class="frame stone fh-way reveal">
    <div class="fh-way-top" style="background-image:url(/assets/img/rutas/tb_{w['img']}.webp?v=2)">
      <img src="/assets/img/rutas/te_{w['img']}.webp?v=2" alt="Emblema del camino {w['nombre']}" loading="lazy" width="92" height="92">
      <div><small>{w['lema']}</small><h3>{w['nombre']}</h3></div>
    </div>
    <div class="fh-way-body">
      <p class="lead">{w['identidad']}</p>
      <div class="fh-cols">
        <div><h4>Cómo se juega</h4>{lista(w['juego'])}</div>
        <div><h4>En la arena</h4><p>{w['arena']}</p></div>
      </div>
      <h4>Hechizos clave</h4>
      {spells(w['hechizos'])}
    </div>
  </article>""")
    quien = f'<div class="frame stone"><h3>¿Es para ti?</h3><p class="lead">{c["paraquien"]}</p></div>'
    if c.get("extra"):
        paraquien = f'<div class="reveal" style="margin-top:26px">{quien}</div>'
    else:
        a = c["accion"]
        paraquien = (f'<div class="split reveal" style="margin-top:26px">{quien}'
                     f'<figure class="shot" data-gallery><img src="{a[0]}" alt="{a[1]}" loading="lazy" width="{a[2]}" height="{a[3]}"></figure></div>')
    p.append(f"""</div></section>

<section class="sec" id="consejos"><div class="wrap">
  <div class="sec-head reveal"><div class="eyebrow">Consejos</div><h2>Para empezar y para ganar</h2><div class="orn"><b></b></div></div>
  <div class="grid g2">
    <div class="frame parch reveal"><h3>Tus primeros pasos</h3>{lista(c['empezar'])}</div>
    <div class="frame reveal"><h3>En la arena</h3>{lista(c['pvp'])}</div>
  </div>
  {paraquien}
  <p class="fh-note">El juego está en desarrollo: los nombres, efectos y cifras de las habilidades pueden cambiar con el equilibrio.</p>
  <div class="fh-gnav" style="margin-top:22px">
    {''.join(f'<a class="btn small" href="/clases/{o["slug"]}/">Guía del {o["nombre"]}</a>' for o in otros)}
    <a class="btn small iron" href="/clases/">Todas las clases</a>
  </div>
</div></section>

</main>

""")
    p.append(FOOT)
    return "\n".join(p)


def pagina_indice():
    desc = "Guías de las seis clases de Forjaz: Guerrero, Mago, Cazador, Pícaro, Brujo y Druida. Qué papel cumple cada una, sus caminos de talentos y consejos para empezar."
    p = [head("Clases y guías · Forjaz", desc, "/clases/", "/assets/img/juego/duelo.webp")]
    p.append("""<header class="pagehead"><div class="wrap">
  <div class="crumbs"><a href="/">Inicio</a> · Clases</div>
  <h1>Clases y guías</h1>
  <p>Seis clases, dieciocho caminos. Elige la que más se parezca a tu forma de jugar y lee su guía antes de entrar a Ellandor.</p>
</div></header>

<main>

<section class="sec"><div class="wrap">
  <div class="fh-classcards">""")
    for c in CLASES:
        ways = "".join(
            f'<figure><img src="/assets/img/rutas/te_{w["img"]}.webp?v=2" alt="" loading="lazy" width="58" height="58">{w["nombre"]}</figure>'
            for w in c["caminos"])
        p.append(f"""    <article class="frame stone fh-classcard reveal">
      <div class="portrait"><img src="{c['foto']}" alt="{c['nombre']} de Forjaz" width="1024" height="1024"></div>
      <div class="tx">
        <h3>{c['nombre']}</h3><span><span class="pill {c['pill']}">{c['tipo']}</span><span class="pill dev">Dificultad {c['stats'][3][1]}</span></span>
        <p>{c['lema']}</p>
        <div class="ways">{ways}</div>
        <a class="btn small" href="/clases/{c['slug']}/">Guía del {c['nombre']}</a>
      </div>
    </article>""")
    p.append("""  </div>

  <div class="grid g2" style="margin-top:34px">
    <div class="frame parch reveal">
      <h3>¿Cuál elijo?</h3>
      <ul class="rune">
        <li><b>Es mi primer juego de este tipo:</b> Guerrero. Aguanta mucho y es fácil de entender.</li>
        <li><b>Me gusta controlar la pelea:</b> Mago, sobre todo por el camino de Escarcha.</li>
        <li><b>Quiero un compañero y moverme mucho:</b> Cazador.</li>
        <li><b>Me gusta aparecer por la espalda:</b> Pícaro, con su sigilo, sus puntos de combo y sus venenos.</li>
        <li><b>Quiero males, fuego verde y demonios:</b> Brujo.</li>
        <li><b>Quiero cambiar de forma según la pelea:</b> Druida (solo elfos y umbríos).</li>
        <li><b>Voy a jugar en móvil:</b> las seis funcionan; el Cazador y el Guerrero son las más cómodas.</li>
        <li><b>Quiero proteger al grupo en las mazmorras:</b> Guerrero por el camino del Baluarte.</li>
      </ul>
    </div>
    <div class="frame reveal">
      <h3>Cómo funcionan los caminos</h3>
      <p>Cada clase tiene tres caminos de trece talentos. El nivel máximo es el 25 y tu personaje reparte <b>21 puntos</b>: trece para llegar al talento final de un camino y ocho para asomarte a los otros dos.</p>
      <ul class="rune">
        <li>Un camino cambia alguno de tus hechizos de serie por otro propio y añade varios nuevos.</li>
        <li>El talento final cambia las reglas de tu clase: es lo que define cómo juegas.</li>
        <li>Si no quieres pensarlo, cada camino trae un reparto recomendado.</li>
        <li>Más adelante puedes tener dos especializaciones y cambiar entre ellas.</li>
      </ul>
    </div>
  </div>
  <figure class="shot reveal" data-gallery style="margin-top:30px"><img src="/assets/img/juego/duelo.webp?v=1" alt="Un nórdico y un itches cruzan sus armas sobre la nieve" loading="lazy" width="1600" height="900"><figcaption>Cada raza tiene sus clases: no todas pueden con todo</figcaption></figure>
</div></section>

</main>

""")
    p.append(FOOT)
    return "\n".join(p)


def main():
    out = ROOT / "clases"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(pagina_indice(), encoding="utf-8", newline="\n")
    for c in CLASES:
        d = out / c["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(pagina_clase(c), encoding="utf-8", newline="\n")
        print("ok", d)


if __name__ == "__main__":
    main()
