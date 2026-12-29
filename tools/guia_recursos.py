#!/usr/bin/env python3
"""Genera la guía de recursos con buscador: /guias/ (materiales, dónde se consiguen y cómo se fabrica cada cosa).

Uso (desde la raíz del repo):
    python tools/guia_recursos.py --datos <recursos.json> --fotos <carpeta> --iconos <raíz del juego> [--mapa <Mapa.jpg>]

`recursos.json` sale de los datos del juego (sin inventar nada). `--fotos` lleva una captura por clave (<clave>.png/jpg) y `fotos.json`
con {id de objeto: [claves]}. Solo se publican iconos propios (`icono_propio`). La página no se edita a mano. Después: python tools/audit.py
"""
import argparse, html, json, re, shutil, sys, unicodedata
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from guias import FOOT, head  # mismo menú, cabecera y pie que las guías de clase

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "guias"
MUNDO = (-480.0, -515.0, 660.0, 657.9845)  # límites del mapa (x mínima, z mínima, x máxima, z máxima)
RAREZA = {0: ("Común", "r0"), 1: ("Poco común", "r1"), 2: ("Raro", "r2"), 3: ("Épico", "r3"), 4: ("Legendario", "r4")}
e = lambda s: html.escape(str(s), quote=True)


def slug(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9]+", "-", "".join(c for c in s if unicodedata.category(c) != "Mn")).strip("-")


def plano(s):
    return slug(s).replace("-", " ")


def webp(src, dst, ancho, calidad=80):
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src)
    im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
    if im.width > ancho:
        im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    limpia = Image.new(im.mode, im.size)  # solo píxeles: sin metadatos
    limpia.paste(im)
    limpia.save(dst, "WEBP", quality=calidad, method=6)
    return limpia.size


def punto(p):
    x0, z0, x1, z1 = MUNDO
    return round(100 * (p[0] - x0) / (x1 - x0), 2), round(100 * (z1 - p[1]) / (z1 - z0), 2)


def mapa(puntos, nombre):
    """Puntos sobre el mapa del juego; los que quedan casi encima se dibujan una vez."""
    vistos, h = set(), []
    for p in puntos:
        a, b = punto(p)
        if (round(a), round(b)) in vistos or not (0 <= a <= 100 and 0 <= b <= 100):
            continue
        vistos.add((round(a), round(b)))
        h.append(f'<i style="left:{a}%;top:{b}%"></i>')
    return f'<div class="gr-map" role="img" aria-label="Mapa de Ellandor con los sitios de {e(nombre)}">{"".join(h)}</div>' if h else ""


def cargar(ruta):
    return json.loads(Path(ruta).read_text(encoding="utf-8-sig"))


CSS = (Path(__file__).resolve().parent / "guia_recursos.css").read_text(encoding="utf-8") if (Path(__file__).resolve().parent / "guia_recursos.css").exists() else ""
JS = (Path(__file__).resolve().parent / "guia_recursos.js").read_text(encoding="utf-8") if (Path(__file__).resolve().parent / "guia_recursos.js").exists() else ""


def miniatura(foto):
    """Recorte cuadrado del centro de la foto (112 px) para la lista: criaturas y personas no tienen icono."""
    from PIL import Image
    raiz = Path(__file__).resolve().parent.parent
    origen = raiz / foto.lstrip("/")
    destino = origen.parent / "mini" / origen.name
    destino.parent.mkdir(exist_ok=True)
    with Image.open(origen) as im:
        w, h = im.size
        lado = int(h * 0.62)
        x, y = (w - lado) // 2, int((h - lado) * 0.55)
        im.convert("RGB").crop((x, y, x + lado, y + lado)).resize((112, 112), Image.LANCZOS).save(destino, "WEBP", quality=80)
    return foto.rsplit("/", 1)[0] + "/mini/" + origen.name


def ficha(f):
    """f: slug, nombre, grupo, etiquetas, rareza, resumen, icono, foto, pie, vias[], puntos[], usos[], consejos[], buscar"""
    rar, cls = RAREZA.get(f.get("rareza"), ("", ""))
    foto = (f'<figure class="shot gr-foto"><img src="{f["foto"]}" alt="{e(f["pie"])}" loading="lazy" width="960" height="540"></figure>' if f.get("foto") else "")
    if not f.get("icono") and f.get("foto"):
        f["icono"] = miniatura(f["foto"])
    ico = f'<img class="gr-ico {cls}" src="{f["icono"]}" alt="" loading="lazy" width="56" height="56">' if f.get("icono") else f'<span class="gr-ico gr-sin {cls}" aria-hidden="true">{e(f["nombre"][0])}</span>'
    etiquetas = "".join(f'<span class="pill dev">{e(t)}</span>' for t in f["etiquetas"] if t)
    vias = "".join(f"<li>{v}</li>" for v in f["vias"])
    usos = f'<h4>Para qué sirve</h4><ul class="gr-usos">{"".join(f"<li>{u}</li>" for u in f["usos"])}</ul>' if f["usos"] else ""
    consejos = "".join(f'<p class="gr-consejo">{e(c)}</p>' for c in f.get("consejos", []))
    m = mapa(f["puntos"], f["nombre"])
    return f"""<details class="gr-f" id="{f['slug']}" data-g="{e(f['grupo'])}" data-o="{e(f.get('oficio', ''))}" data-b="{e(f['buscar'])}">
<summary>{ico}<span class="gr-t"><b class="{cls}">{e(f['nombre'])}</b><small>{e(f['resumen'])}</small></span></summary>
<div class="gr-c"><p>{etiquetas}{f'<span class="pill gr-r {cls}">{rar}</span>' if rar else ''}</p>{f'<p class="gr-d">{e(f["descripcion"])}</p>' if f.get('descripcion') else ''}
<div class="gr-2{'' if foto or m else ' gr-1'}"><div><h4>{e(f['titulo_vias'])}</h4><ol class="gr-pasos">{vias}</ol>{consejos}{usos}</div>{f'<div>{foto}{m}</div>' if foto or m else ''}</div>
<a class="gr-link" href="#{f['slug']}">Enlace a esta ficha</a></div></details>"""


def pagina(fichas, grupos, oficios, tutorial, version):
    desc = "Busca cualquier mineral, hierba, tela, piel, gema u objeto de Forjaz y mira dónde está, quién lo suelta y cómo se fabrica, con capturas del juego y mapa."
    chips = '<button type="button" class="gr-chip on" data-g="">Todo</button>' + "".join(
        f'<button type="button" class="gr-chip" data-g="{e(g)}">{e(g)} <span>{n}</span></button>' for g, n in grupos)
    ofis = '<option value="">Todos los oficios</option>' + "".join(f"<option>{e(o)}</option>" for o in oficios)
    cab = head("Guías de recursos · Forjaz", desc, "/guias/", "/guias/img/portada.webp").replace("</head>", f"<style>{CSS}</style></head>")
    cab = cab.replace('<a href="/clases/" aria-current="page">', '<a href="/clases/">').replace('<a href="/guias/">', '<a href="/guias/" aria-current="page">')
    return cab + f"""
<header class="pagehead"><div class="wrap">
  <div class="crumbs"><a href="/">Inicio</a> · Guías</div>
  <h1>Guías de recursos</h1>
  <p>Escribe lo que buscas: un mineral, una hierba, una tela, una criatura o una zona. Cada ficha dice dónde está y cómo conseguirlo.</p>
</div></header>
<main class="gr">
<div class="gr-barra"><div class="wrap">
  <label class="sr" for="gr-q">Buscar en la guía</label>
  <input id="gr-q" type="search" placeholder="Busca: cobre, lino, lobo, poción…" autocomplete="off" enterkeyhint="search">
  <label class="sr" for="gr-o">Oficio</label><select id="gr-o">{ofis}</select>
  <div class="gr-chips" role="group" aria-label="Tipo">{chips}</div>
  <p class="gr-n" aria-live="polite"><span id="gr-n">{len(fichas)}</span> fichas · datos de la versión {e(version)}</p>
</div></div>
<section class="wrap" id="gr-tutorial">{tutorial}</section>
<section class="wrap gr-lista" id="gr-lista">
{chr(10).join(ficha(f) for f in fichas)}
<p class="gr-nada" id="gr-nada" hidden>Nada con ese nombre. Prueba con una palabra más corta o quita el filtro.</p>
</section>
</main>
<script>{JS}</script>
""" + FOOT


GRUPOS = {
    "Minerales y piedras": ("mena", "piedra"),
    "Gemas": ("gema en bruto", "gema tallada", "gema", "piedra de estadística"),
    "Hierbas": ("hierba", "planta de veneno"),
    "Telas e hilos": ("tela", "hilo", "tinte"),
    "Pieles y despojos": ("piel", "despojo", "trofeo", "almeja"),
    "Lingotes y forja": ("lingote", "forja", "esencia", "fase"),
    "Pociones y mejoras": ("poción", "venda", "veneno", "mejora", "tambor", "kit de reparación", "comida", "bebida"),
}
GRUPO_DE = {t: g for g, ts in GRUPOS.items() for t in ts}
ORDEN = list(GRUPOS) + ["Equipo fabricado", "Criaturas", "Maestros y vendedores"]
RAR = {"común": 0, "poco común": 1, "raro": 2, "épico": 3, "legendario": 4}
VIA = {"nodo": "Recolectar", "desollar": "Desollar", "criatura": "De criaturas", "jefe": "De jefes", "vendedor": "Comprar", "receta": "Fabricar", "misión": "Misión", "otro": "Otra forma"}
LARGO_USOS = 10


def frase(s):
    return s if s.endswith((".", "!", "?")) else s + "."


def unir(nombres):
    nombres = list(nombres)
    return nombres[0] if len(nombres) == 1 else ", ".join(nombres[:-1]) + " y " + nombres[-1] if nombres else ""


def receta_texto(r, enlace):
    partes = [f'{x["cantidad"]} {enlace(x["id"], x["nombre"])}' for x in r["reactivos"]]
    n = r["produce"]["cantidad"]
    origen = "La sabes al aprender el oficio." if r["origen"] == "maestro" and not r["coste_leccion_cobre"] else frase(r["de_donde_sale"] or "")
    lugar = f' Se hace en: {e(r["lugar"])}.' if r.get("lugar") else ""
    return (f'<b>Fabricar</b> con {e(r["oficio"])} (habilidad {r["habilidad"]}): {" + ".join(partes)}'
            f'{f" → {n} unidades" if n and n > 1 else ""}. {e(origen)}{lugar}')


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--datos", required=True)
    p.add_argument("--juego", required=True, help="raíz del proyecto del juego (iconos y mapa)")
    p.add_argument("--fotos", required=True)
    p.add_argument("--version", required=True)
    a = p.parse_args()
    d, juego, fotos_dir = cargar(a.datos), Path(a.juego), Path(a.fotos)
    fotos = cargar(fotos_dir / "fotos.json")  # {clave: {"archivo":…, "pie":…}}; claves: o:<id>, c:<criatura>, n:<npc>, t:<paso del tutorial>
    img, ico = OUT / "img", OUT / "ico"
    for carpeta in (img, ico):
        shutil.rmtree(carpeta, ignore_errors=True)

    hechas = {}
    por_nombre = {"o:" + o["nombre"]: f'o:{o["id"]}' for o in d["objetos"]}  # el tutorial cita los objetos por su nombre

    def foto(*claves):
        for c in claves:
            c = por_nombre.get(c, c)
            f = fotos.get(c)
            if not f:
                continue
            if f["archivo"] not in hechas:
                nombre = slug(Path(f["archivo"]).stem) + ".webp"
                webp(fotos_dir / f["archivo"], img / nombre, 960)
                hechas[f["archivo"]] = "/guias/img/" + nombre
            return hechas[f["archivo"]], f["pie"]
        return None, ""

    iconos = {}

    def icono(o):
        ruta = o.get("icono")
        if not ruta or not o.get("icono_propio") or "/Original/" not in ruta or not (juego / ruta).exists():
            return None
        if ruta not in iconos:
            nombre = slug(Path(ruta).stem) + ".webp"
            webp(juego / ruta, ico / nombre, 96, 82)
            iconos[ruta] = "/guias/ico/" + nombre
        return iconos[ruta]

    posible = lambda o: any(not v.get("no_disponible") for v in o["como_se_consigue"])
    objetos = [o for o in d["objetos"] if posible(o)]
    imposibles = {o["id"] for o in d["objetos"]} - {o["id"] for o in objetos}
    recetas = {r["id"]: r for r in d["recetas"] if r["disponible"] and not any(x["id"] in imposibles for x in r["reactivos"])}
    usados, slugs = set(), {}

    def nuevo(nombre, resto=""):
        s = slug(nombre)
        if s in usados:
            s = slug(f"{nombre} {resto}")
        base, k = s, 2
        while s in usados:
            s, k = f"{base}-{k}", k + 1
        usados.add(s)
        return s

    for o in objetos:
        slugs[o["id"]] = nuevo(o["nombre"], o["tipo"])
    enlace = lambda i, n: f'<a href="#{slugs[i]}">{e(n)}</a>' if i in slugs else e(n)

    fichas, suelta = [], {}
    for o in objetos:
        vias, puntos, claves, oficios, zonas = [], [], [f'o:{o["id"]}'], set(o["oficio"] or []), []
        for v in sorted((v for v in o["como_se_consigue"] if not v.get("no_disponible")), key=lambda v: list(VIA).index(v["via"])):
            if v["via"] == "receta":
                if v["receta"] in recetas:
                    vias.append(receta_texto(recetas[v["receta"]], enlace))
                    oficios.add(recetas[v["receta"]]["oficio"])
                continue
            t = f'<b>{VIA[v["via"]]}.</b> {e(frase(v["detalle"]))}'
            extra = []
            if v.get("probabilidad") and v["probabilidad"] < 1:
                pc = v["probabilidad"] * 100
                extra.append(f"probabilidad {'menos del 1' if pc < 1 else round(pc)} %")
            if v.get("cantidad") and v["cantidad"] not in ("1", "0"):
                extra.append(f'{v["cantidad"]} por vez')
            if v.get("reaparicion"):
                extra.append(f'reaparece en {v["reaparicion"]}')
            vias.append(t + (f' <small>({e("; ".join(extra))})</small>' if extra else ""))
            zonas += [z for z in v["zonas"] if z not in zonas]
            puntos += [(n["x"], n["z"]) for n in v.get("nodos", [])]
            for c in v.get("criaturas", []):
                claves.append("c:" + c["nombre"])
                suelta.setdefault(c["nombre"], {})[o["id"]] = v["via"]
            claves += ["n:" + n["nombre"] for n in v.get("vendedores", [])]
        if not vias:
            continue
        if not puntos:
            nombres = {c["nombre"] for v in o["como_se_consigue"] for c in v.get("criaturas", [])}
            puntos = [(q["x"], q["z"]) for c in d["criaturas"] if c["nombre"] in nombres and not c["mazmorra"] for q in c["puntos"]]
        usos = [f'{enlace(recetas[u["id"]]["produce"]["id"], u["nombre"])} <small>· {e(u["oficio"])} {u["habilidad"]}, pide {u["cantidad"]}</small>' for u in o["usos"] if u["id"] in recetas]
        if len(usos) > LARGO_USOS:
            usos = usos[:LARGO_USOS] + [f"Y {len(usos) - LARGO_USOS} recetas más."]
        f, pie = foto(*claves)
        g = GRUPO_DE[o["tipo"]]
        fichas.append(dict(slug=slugs[o["id"]], nombre=o["nombre"], grupo=g, etiquetas=[o["tipo"].capitalize()] + sorted(oficios), rareza=RAR[o["rareza"]],
                           resumen=(unir(zonas[:2]) + (f" y {len(zonas) - 2} zonas más" if len(zonas) > 2 else "") if zonas else "Se fabrica"), descripcion=o["descripcion"],
                           icono=icono(o), foto=f, pie=pie, titulo_vias="Cómo conseguirlo", vias=vias, puntos=puntos, usos=usos, consejos=o["consejos"],
                           oficio="|".join(sorted(oficios)), buscar=plano(" ".join([o["nombre"], o["tipo"], g, *oficios, *zonas, *(c[2:] for c in claves[1:])]))))

    # Equipo que se fabrica: una ficha por receta.
    for r in recetas.values():
        if r["produce"]["tipo"] != "equipo":
            continue
        s = nuevo(r["produce"]["nombre"], r["oficio"])
        fichas.append(dict(slug=s, nombre=r["produce"]["nombre"], grupo="Equipo fabricado", etiquetas=[r["oficio"], f'Habilidad {r["habilidad"]}'], resumen=f'{r["oficio"]} {r["habilidad"]}',
                           icono=icono(r), foto=None, pie="", titulo_vias="Cómo se hace", vias=[receta_texto(r, enlace)], puntos=[], usos=[], consejos=[], oficio=r["oficio"],
                           buscar=plano(" ".join([r["produce"]["nombre"], r["oficio"], "equipo", *(x["nombre"] for x in r["reactivos"])]))))

    nombre_de = {o["id"]: o["nombre"] for o in objetos}
    for c in sorted(d["criaturas"], key=lambda c: (c["nivel_min"] or 0, c["nombre"])):
        cosas = suelta.get(c["nombre"], {})
        if not c["zonas"]:
            continue
        nivel = f'Nivel {c["nivel_min"]}' + (f'-{c["nivel_max"]}' if c["nivel_max"] and c["nivel_max"] != c["nivel_min"] else "")
        f, pie = foto("c:" + c["nombre"])
        vias = [f'Está en {e(unir(c["zonas"]))}.'] + ([f'<b>{"Desollar" if v == "desollar" else "Botín"}:</b> ' + ", ".join(enlace(i, nombre_de[i]) for i, w in cosas.items() if w == v and i in nombre_de) + "." for v in dict.fromkeys(cosas.values())])
        fichas.append(dict(slug=nuevo(c["nombre"], "criatura"), nombre=c["nombre"], grupo="Criaturas", etiquetas=[nivel, "Élite" if c["elite"] else "", "Mazmorra" if c["mazmorra"] else ""],
                           resumen=f'{nivel} · {unir(c["zonas"][:2])}', icono=None, foto=f, pie=pie, titulo_vias="Dónde está y qué suelta", vias=vias,
                           puntos=[] if c["mazmorra"] else [(q["x"], q["z"]) for q in c["puntos"]], usos=[], consejos=[], oficio="",
                           buscar=plano(" ".join([c["nombre"], "criatura", *c["zonas"], *(nombre_de.get(i, "") for i in cosas)]))))

    for n in d["maestros_y_vendedores"]:
        f, pie = foto("n:" + n["nombre"])
        papel = n["titulo"] or n["papel"]
        vias = [f'Está en {e(n["lugar"])}.'] + ([f'Enseña {e(n["oficio"])}{" hasta el nivel de maestría" if n["gran_maestro"] else ""}.'] if n["oficio"] else []) + [e(frase(x if isinstance(x, str) else x.get("detalle") or x.get("nombre", ""))) for x in n["ofrece"]]
        fichas.append(dict(slug=nuevo(n["nombre"], n["papel"]), nombre=n["nombre"], grupo="Maestros y vendedores", etiquetas=[papel], resumen=f'{papel} · {n["lugar"]}', icono=None, foto=f, pie=pie,
                           titulo_vias="Dónde está y qué ofrece", vias=vias, puntos=[(n["x"], n["z"])], usos=[], consejos=[], oficio=n["oficio"] or "",
                           buscar=plano(" ".join([n["nombre"], papel, n["papel"], n["oficio"] or "", n["lugar"]]))))

    fichas.sort(key=lambda f: ORDEN.index(f["grupo"]))
    grupos = [(g, sum(f["grupo"] == g for f in fichas)) for g in ORDEN]
    webp(juego / "Assets/_Project/Original/Sprites/Mapa/Mapa_Ellandor.jpg", img / "mapa.webp", 1000, 70)
    portada = fotos.get("t:portada") or next(iter(fotos.values()))
    webp(fotos_dir / portada["archivo"], img / "portada.webp", 1200)
    oficios = sorted({o for f in fichas for o in f["oficio"].split("|") if o})
    pasos = cargar(Path(__file__).resolve().parent / "guia_tutorial.json")
    tut = '<div class="gr-tuto"><h2>Cómo se consigue cada cosa</h2><p>Los oficios paso a paso. Si ya sabes lo que buscas, escríbelo arriba.</p><ol class="gr-tp">'
    for s in pasos:
        f, pie = foto(*s["fotos"])
        tut += ("<li>" + (f'<figure class="shot gr-foto"><img src="{f}" alt="{e(pie)}" loading="lazy" width="960" height="540"></figure>' if f else "")
                + f'<h3>{e(s["titulo"])}</h3>' + "".join(f"<p>{x}</p>" for x in s["pasos"]) + "</li>")
    tut += "</ol></div>"
    OUT.mkdir(exist_ok=True)
    html_ = pagina(fichas, grupos, oficios, tut, a.version)
    (OUT / "index.html").write_text(html_, encoding="utf-8", newline="\n")
    print(f"{len(fichas)} fichas, {sum(bool(f['foto']) for f in fichas)} con foto, {len(hechas)} fotos, {len(iconos)} iconos, {len(html_) // 1024} KB")
    print({g: n for g, n in grupos})


if __name__ == "__main__":
    main()
