#!/usr/bin/env python3
"""Generador estático determinista del sitio documental Chainstack.

Lee el atlas (árbol de carpetas del repositorio), la matriz de validación
de aportes-casa/matriz/ y los datos de aportes-casa/datos/, y reconstruye
sitio/dist/ con HTML y CSS estáticos. Solo biblioteca estándar.

Uso:  python3 sitio/generar.py
"""
import html
import json
import re
import shutil
from pathlib import Path

SITIO = Path(__file__).resolve().parent
RAIZ = SITIO.parent
APORTES = RAIZ / "aportes-casa"
DATOS = APORTES / "datos"
DIST = SITIO / "dist"
BASE_URL = "https://chainstack.criptoinversiones.net/"

PAGINAS = [
    ("index.html", "Portada"),
    ("mapa.html", "El mapa"),
    ("validacion.html", "Validación"),
    ("demostracion.html", "Demostración"),
    ("cumplimiento.html", "Cumplimiento"),
    ("aportes.html", "Aportes"),
]

EXCLUIR_ARBOL = {".git", ".github", "sitio", "aportes-casa", "excalidraw", "scripts"}


# ---------- utilidades ----------

def esc(texto):
    return html.escape(str(texto), quote=True)


def md_en_linea(texto):
    """Formato mínimo en línea: `código`, **negrita**, [texto](url)."""
    s = esc(texto)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return s


def cargar_json(nombre):
    with open(DATOS / nombre, encoding="utf-8") as f:
        return json.load(f)


# ---------- átomos y moléculas de renderizado ----------

def chip(veredicto):
    v = veredicto.strip()
    clase = {
        "Cubierto": "chip--cubierto",
        "Parcial": "chip--parcial",
        "Hueco": "chip--hueco",
    }.get(v)
    if clase is None:
        if v.startswith("No aplica"):
            clase, v = "chip--no-aplica", "No aplica (decisión)"
        elif v.startswith("Extensión"):
            clase, v = "chip--extension", "Extensión propia"
        elif v.startswith("A verificar"):
            clase, v = "chip--verificar", "A verificar"
        else:
            clase = "chip--no-aplica"
    return f'<span class="chip {clase}">{esc(v)}</span>'


def cabecera(activa):
    enlaces = []
    for archivo, nombre in PAGINAS:
        marca = ' class="activa"' if archivo == activa else ""
        enlaces.append(f'<a href="{archivo}"{marca}>{nombre}</a>')
    nav = "\n        ".join(enlaces)
    return f"""<header class="cabecera">
  <div class="interior">
    <a class="marca" href="index.html">Chainstack<span class="punto">.</span></a>
    <p class="lema">Atlas Web3 de referencia y espejo de validación del modelo monetario de Cripto Inversiones.</p>
    <nav class="nav-principal">
        {nav}
    </nav>
  </div>
</header>"""


def pie(fecha):
    return f"""<footer class="pie">
  <div class="interior">
    <div>
      <h4>El atlas</h4>
      <p>Atlas Web3 (Web3 百科图谱) de la comunidad LearnBlockchain (登链社区), reproducido con crédito y bajo su licencia (GPL v2).</p>
      <p><a href="https://learnblockchain.cn/maps/Roadmap">Ver el proyecto original</a></p>
    </div>
    <div>
      <h4>La casa</h4>
      <p>La matriz de validación, los datos del modelo y este sitio son aportes de Edson Solorzano — Cripto Inversiones, generados desde el repositorio (rama <code>aportes-casa</code>).</p>
      <p>Contacto institucional: <a href="mailto:contacto@criptoinversiones.net">contacto@criptoinversiones.net</a></p>
    </div>
    <div>
      <h4>Estado</h4>
      <p>Sistema en red de pruebas (BNB Smart Chain testnet, cadena 97). Instantánea documental del {esc(fecha)}.</p>
      <p>Sin oferta pública ni captación: ver <a href="cumplimiento.html">Cumplimiento</a>.</p>
    </div>
  </div>
</footer>"""


def tarjeta_modelo(numero, titulo, texto):
    return f"""<article class="tarjeta">
      <span class="numero">{numero:02d}</span>
      <h3>{esc(titulo)}</h3>
      <p>{esc(texto)}</p>
    </article>"""


def ficha_pieza(pieza, explorador):
    url = explorador + pieza["direccion"]
    return f"""<article class="ficha-pieza">
      <span class="nombre">{esc(pieza["nombre"])}</span>
      <span class="rol">{esc(pieza["rol"])}</span>
      <span class="direccion">{esc(pieza["direccion"])}</span>
      <a class="explorar" href="{esc(url)}">Verificar en BSCScan testnet</a>
    </article>"""


def tabla_validacion(filas):
    partes = ['<div class="tabla-scroll"><table class="tabla">',
              "<thead><tr><th>Dominio del mapa</th><th>Componente de la casa</th>"
              "<th>Veredicto</th><th>Evidencia / nota</th></tr></thead><tbody>"]
    for fila in filas:
        dominio, componente, veredicto, nota = (fila + ["", "", "", ""])[:4]
        partes.append(
            "<tr>"
            f'<td class="dominio">{md_en_linea(dominio)}</td>'
            f"<td>{md_en_linea(componente)}</td>"
            f"<td>{chip(veredicto)}</td>"
            f'<td class="nota">{md_en_linea(nota)}</td>'
            "</tr>"
        )
    partes.append("</tbody></table></div>")
    return "\n".join(partes)


# ---------- lectura de la matriz ----------

def _filas_tabla(bloque):
    filas = []
    for linea in bloque:
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c or "-") for c in celdas):
            continue  # fila separadora
        filas.append(celdas)
    return filas[1:] if filas else []  # fuera la cabecera


def parsear_matriz():
    ruta = APORTES / "matriz" / "MATRIZ-validacion-web3map.md"
    if not ruta.exists():
        return None
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    secciones, actual = {}, None
    for linea in lineas:
        if linea.startswith("## "):
            actual = linea[3:].strip()
            secciones[actual] = []
        elif actual is not None:
            secciones[actual].append(linea)

    def clave(prefijo):
        for k in secciones:
            if k.startswith(prefijo):
                return k
        return None

    def parte(prefijo):
        k = clave(prefijo)
        if k is None:
            return []
        subsecciones, sub, bloque = [], None, []
        def cerrar():
            if sub is not None:
                sub["filas"] = _filas_tabla(bloque)
                subsecciones.append(sub)
        for linea in secciones[k]:
            if linea.startswith("### "):
                cerrar()
                sub, bloque = {"titulo": linea[4:].strip(), "filas": []}, []
            elif linea.lstrip().startswith("|"):
                if sub is None:
                    sub, bloque = {"titulo": "", "filas": []}, []
                bloque.append(linea)
        cerrar()
        return [s for s in subsecciones if s["filas"]]

    def lista_numerada(prefijo):
        k = clave(prefijo)
        if k is None:
            return []
        items = []
        for linea in secciones[k]:
            m = re.match(r"\d+\.\s+(.*)", linea.strip())
            if m:
                items.append(m.group(1))
        return items

    def lista_guion(prefijo):
        k = clave(prefijo)
        if k is None:
            return []
        return [l.strip()[2:] for l in secciones[k] if l.strip().startswith("- ")]

    def parrafos(prefijo):
        k = clave(prefijo)
        if k is None:
            return []
        texto = " ".join(l.strip() for l in secciones[k] if l.strip())
        return [texto] if texto else []

    return {
        "parte_a": parte("Parte A"),
        "parte_b": parte("Parte B"),
        "hallazgos": lista_numerada("Hallazgos"),
        "extensiones": lista_guion("Extensiones"),
        "limites": parrafos("Límites"),
    }


# ---------- lectura del árbol del atlas ----------

def arbol_mapa(datos_mapa):
    areas = []
    configuradas = set()
    for area in datos_mapa["areas"]:
        carpeta = RAIZ / area["carpeta"]
        configuradas.add(area["carpeta"])
        grupos, total = {}, 0
        if carpeta.is_dir():
            for ruta in sorted(carpeta.rglob("*.md")):
                rel = ruta.parent.relative_to(RAIZ).as_posix()
                nombre = ruta.name[:-3]
                grupos.setdefault(rel, []).append(nombre)
                total += 1
        areas.append({**area, "grupos": dict(sorted(grupos.items())), "total": total})
    for carpeta in sorted(RAIZ.iterdir()):
        if (carpeta.is_dir() and carpeta.name not in EXCLUIR_ARBOL
                and carpeta.name not in configuradas):
            mds = list(carpeta.rglob("*.md"))
            if mds:
                grupos = {}
                for ruta in sorted(mds):
                    rel = ruta.parent.relative_to(RAIZ).as_posix()
                    grupos.setdefault(rel, []).append(ruta.name[:-3])
                areas.append({"carpeta": carpeta.name, "nombre": carpeta.name,
                              "descripcion": "", "grupos": dict(sorted(grupos.items())),
                              "total": len(mds)})
    return areas


def area_mapa(area, abierta=False):
    grupos = []
    for ruta, nombres in area["grupos"].items():
        items = "".join(f"<li>{esc(n)}</li>" for n in nombres)
        grupos.append(
            f'<div class="grupo-entradas"><span class="ruta">{esc(ruta)}/</span>'
            f"<ul>{items}</ul></div>"
        )
    open_attr = " open" if abierta else ""
    desc = f'<p class="descripcion">{esc(area["descripcion"])}</p>' if area["descripcion"] else ""
    return f"""<details class="area-mapa"{open_attr}>
  <summary><span class="nombre">{esc(area["nombre"])}</span>
  <span class="cuenta">{area["total"]} entradas</span>
  <span class="ruta" style="font-family:var(--font-mono);font-size:var(--text-xs)">{esc(area["carpeta"])}/</span></summary>
  <div class="cuerpo">{desc}{''.join(grupos)}</div>
</details>"""


# ---------- páginas ----------

def pagina_portada(modelo, matriz):
    tarjetas = "\n".join(
        tarjeta_modelo(i + 1, m["titulo"], m["texto"]) for i, m in enumerate(modelo["modelo"])
    )
    cifras = "\n".join(
        f'<div><div class="cifra-numero">{esc(c["cifra"])}</div>'
        f'<div class="cifra-etiqueta">{esc(c["etiqueta"])}</div></div>'
        for c in modelo["demostracion"]["cifras"]
    )
    hallazgos = ""
    if matriz and matriz["hallazgos"]:
        items = "\n".join(f"<li>{md_en_linea(h)}</li>" for h in matriz["hallazgos"][:3])
        hallazgos = f"""<section class="seccion">
  <div class="cabecera-seccion"><span class="num-seccion">03</span><h2>Lo que el espejo devuelve</h2></div>
  <p>Validarse contra el mapa también es publicar los huecos. Estos son los tres primeros hallazgos de la matriz, por importancia:</p>
  <ol class="lista-hallazgos">{items}</ol>
  <p><a href="validacion.html">Leer la validación completa, dominio a dominio</a></p>
</section>"""
    return f"""<section class="portada-hero">
  <span class="etiqueta">Documentación y demostración del modelo</span>
  <h1>Un atlas Web3, y el espejo donde esta casa se valida contra él.</h1>
  <p class="bajada">Este sitio reúne dos cosas: el atlas Web3 de la comunidad LearnBlockchain —513 entradas que mapean la tecnología completa— y los resultados de nuestros desarrollos cruzados contra ese mapa, veredicto a veredicto. Incluye la documentación del modelo monetario de Cripto Inversiones y su demostración en red de pruebas.</p>
  <p><span class="aviso-testnet">Estado: red de pruebas (BNB Smart Chain testnet, cadena 97). Sin operación en red principal.</span></p>
</section>

<section class="seccion">
  <div class="cabecera-seccion"><span class="num-seccion">01</span><h2>El modelo, en breve</h2></div>
  <div class="rejilla">
{tarjetas}
  </div>
</section>

<section class="seccion">
  <div class="cabecera-seccion"><span class="num-seccion">02</span><h2>La demostración en cifras</h2></div>
  <div class="banda-cifras">
{cifras}
  </div>
  <p style="margin-top:var(--space-4)">Cada pieza citada es verificable en el explorador público de la red de pruebas. <a href="demostracion.html">Ir a la demostración, pieza a pieza</a></p>
</section>
{hallazgos}"""


def pagina_mapa(datos_mapa, areas):
    bloques = "\n".join(area_mapa(a, abierta=(i == 0)) for i, a in enumerate(areas))
    return f"""<span class="etiqueta">Documentación original</span>
<h1>El mapa original</h1>
<p>El atlas Web3 (Web3 百科图谱) de la comunidad LearnBlockchain (登链社区) organiza el territorio completo de esta tecnología en {datos_mapa["total_entradas"]} entradas: desde los fundamentos —consenso, criptografía, tokens— hasta la capa de aplicación —DeFi, oráculos, billeteras, puentes—. Es la documentación contra la que esta casa contrasta sus desarrollos.</p>
<p>{esc(datos_mapa["credito"])} Se distribuye bajo la {esc(datos_mapa["licencia_original"])} El proyecto original puede consultarse en <a href="{esc(datos_mapa["enlace_original"])}">learnblockchain.cn/maps/Roadmap</a>. Las entradas se listan con sus nombres originales; este fork no las modifica.</p>
<p>{esc(datos_mapa["material_complementario"])}</p>
<hr class="regla-oro">
{bloques}"""


def _bloque_parte(titulo, subsecciones):
    partes = []
    for sub in subsecciones:
        encabezado = f"<h3>{esc(sub['titulo'])}</h3>\n" if sub["titulo"] else ""
        partes.append(encabezado + tabla_validacion(sub["filas"]))
    return f"""<section class="seccion">
  <div class="cabecera-seccion"><h2>{esc(titulo)}</h2></div>
  {'<hr class="regla-fina">'.join(partes)}
</section>"""


def pagina_validacion(matriz):
    if matriz is None:
        return """<span class="etiqueta">Comparación</span>
<h1>Validación</h1>
<p>La matriz de validación está en construcción. El generador ya está conectado a su fuente (<code>aportes-casa/matriz/</code>): en cuanto el documento exista en el repositorio, esta página renderizará sus tablas completas en la próxima generación.</p>"""
    parte_a = _bloque_parte("Parte A — Todos los desarrollos", matriz["parte_a"])
    parte_b = _bloque_parte("Parte B — El sistema monetario (cruce fino)", matriz["parte_b"])
    hallazgos = "\n".join(f"<li>{md_en_linea(h)}</li>" for h in matriz["hallazgos"])
    extensiones = "\n".join(f"<li>{md_en_linea(e)}</li>" for e in matriz["extensiones"])
    limites = "\n".join(f"<p>{md_en_linea(p)}</p>" for p in matriz["limites"])
    return f"""<span class="etiqueta">Comparación</span>
<h1>Validación: el mapa contra la casa</h1>
<p>Cada dominio del atlas se cruza con el componente real de la casa y recibe un veredicto: <strong>Cubierto</strong> (existe componente propio alineado), <strong>Parcial</strong> (existe, incompleto o en construcción), <strong>No aplica (decisión)</strong> (excluido por una decisión consciente y citada), <strong>Hueco</strong> (el mapa lo trata como territorio y la casa no tiene nada: es un hallazgo), <strong>Extensión propia</strong> (invención de la casa que el mapa no contiene) y <strong>A verificar</strong> (el estado no consta en las fuentes). La matriz valida amplitud y terminología, no corrección ni seguridad.</p>
<p>Advertencia de lectura: «Cubierto» significa diseño construido y verificado en red de pruebas, no operación en producción.</p>
{parte_a}
{parte_b}
<section class="seccion">
  <div class="cabecera-seccion"><h2>Hallazgos — los huecos reales, por importancia</h2></div>
  <ol class="lista-hallazgos">{hallazgos}</ol>
</section>
<section class="seccion">
  <div class="cabecera-seccion"><h2>Extensiones propias — donde el sistema supera al mapa</h2></div>
  <ul>{extensiones}</ul>
</section>
<section class="seccion">
  <div class="cabecera-seccion"><h2>Límites de esta validación</h2></div>
  {limites}
</section>"""


def pagina_demostracion(modelo):
    demo = modelo["demostracion"]
    fichas = "\n".join(ficha_pieza(p, demo["explorador"]) for p in demo["piezas"])
    cifras = "\n".join(
        f'<div><div class="cifra-numero">{esc(c["cifra"])}</div>'
        f'<div class="cifra-etiqueta">{esc(c["etiqueta"])}</div></div>'
        for c in demo["cifras"]
    )
    return f"""<span class="etiqueta">Demostración</span>
<h1>El modelo, demostrado en red de pruebas</h1>
<p>Las piezas del sistema existen y son públicas: cualquier persona puede abrir el explorador y comprobar el código desplegado, su verificación y sus registros. Red: <strong>{esc(demo["red"])}</strong>.</p>
<p><span class="aviso-testnet">{esc(demo["nota"])}</span></p>
<div class="banda-cifras" style="margin:var(--space-6) 0">
{cifras}
</div>
<h2>Piezas principales</h2>
<div class="rejilla-2">
{fichas}
</div>
<hr class="regla-fina">
<p>La serie fiduciaria completa —las 161 monedas ISO_f— cuelga del FiatFRegistry citado arriba: cada clon enlaza al mismo registro, que es la única fuente de verdad de la serie. La verificación de código fuente está publicada en dos fuentes independientes (Sourcify y BSCScan, coincidencia exacta) para los 34 contratos del sistema.</p>
<p>El ejercicio de validación en vivo del ecosistema —operación intensiva con billeteras efímeras y bots sobre estas piezas— es el paso previo registrado antes de cualquier decisión sobre la red principal.</p>"""


def pagina_cumplimiento(cumplimiento):
    secciones = "\n".join(
        f"""<section class="seccion">
  <div class="cabecera-seccion"><h2>{esc(s["titulo"])}</h2></div>
  <p>{esc(s["texto"])}</p>
</section>""" for s in cumplimiento["secciones"]
    )
    return f"""<span class="etiqueta">Marco del proyecto</span>
<h1>Cumplimiento</h1>
<p>Esta página fija la naturaleza de lo documentado en el sitio y los límites dentro de los que debe leerse. Es parte permanente de la publicación, no una nota al pie.</p>
{secciones}"""


def pagina_aportes():
    return """<span class="etiqueta">Cómo se construye esto</span>
<h1>Aportes: de este repositorio salen los resultados</h1>
<p>Este sitio no se escribe a mano: se <strong>genera desde el repositorio</strong> que aloja el atlas. El fork recibe los aportes de la casa en una carpeta y una rama propias, sin tocar una sola entrada original del mapa.</p>

<section class="seccion">
  <div class="cabecera-seccion"><h2>El área de aportes</h2></div>
  <div class="tabla-scroll"><table class="tabla">
    <thead><tr><th>Ruta en el repositorio</th><th>Qué contiene</th></tr></thead>
    <tbody>
      <tr><td class="dominio"><code>aportes-casa/matriz/</code></td><td class="nota">La matriz de validación: el cruce completo entre el mapa y el sistema de la casa, con sus veredictos.</td></tr>
      <tr><td class="dominio"><code>aportes-casa/resultados/</code></td><td class="nota">Instantáneas de los resultados de los desarrollos (repos estudiados e implementados, con veredicto) que alimentan la comparación.</td></tr>
      <tr><td class="dominio"><code>aportes-casa/datos/</code></td><td class="nota">Datos pequeños y auditables: resumen del modelo, piezas desplegadas con sus direcciones, etiquetas del mapa y textos de cumplimiento.</td></tr>
      <tr><td class="dominio"><code>sitio/</code></td><td class="nota">El generador determinista (Python, solo biblioteca estándar), las plantillas y el sistema de diseño atómico del sitio.</td></tr>
    </tbody>
  </table></div>
</section>

<section class="seccion">
  <div class="cabecera-seccion"><h2>El flujo de publicación</h2></div>
  <ol>
    <li>Se actualiza la fuente: la matriz, los resultados o los datos, en la rama <code>aportes-casa</code>.</li>
    <li>Se ejecuta <code>python3 sitio/generar.py</code>: el generador lee el árbol del atlas, la matriz y los datos, y reconstruye el sitio completo en <code>sitio/dist/</code>.</li>
    <li>Se publica el contenido de <code>dist/</code> en el alojamiento. Mismo insumo, mismo sitio: la generación es determinista y reproducible por cualquiera con el repositorio.</li>
  </ol>
</section>

<section class="seccion">
  <div class="cabecera-seccion"><h2>Reglas del área</h2></div>
  <ul>
    <li>El atlas original no se modifica: las 513 entradas permanecen intactas y acreditadas a la comunidad LearnBlockchain (GPL v2).</li>
    <li>Nada de secretos: solo direcciones públicas de red de pruebas y documentación verificable.</li>
    <li>Toda afirmación del sitio debe poder comprobarse desde el propio repositorio o desde el explorador público enlazado.</li>
  </ul>
</section>"""


# ---------- ensamblado ----------

def render(plantilla, titulo, descripcion, canonica, activa, contenido, fecha):
    return (plantilla
            .replace("{{TITULO}}", esc(titulo))
            .replace("{{DESCRIPCION}}", esc(descripcion))
            .replace("{{CANONICA}}", esc(canonica))
            .replace("{{CABECERA}}", cabecera(activa))
            .replace("{{CONTENIDO}}", contenido)
            .replace("{{PIE}}", pie(fecha)))


def main():
    modelo = cargar_json("modelo.json")
    datos_mapa = cargar_json("mapa.json")
    cumplimiento = cargar_json("cumplimiento.json")
    matriz = parsear_matriz()
    areas = arbol_mapa(datos_mapa)
    plantilla = (SITIO / "plantillas" / "pagina.html").read_text(encoding="utf-8")
    sitio_info = modelo["sitio"]
    fecha = sitio_info["fecha_instantanea"]
    desc = sitio_info["descripcion"]
    nombre = sitio_info["nombre"]

    paginas = {
        "index.html": (nombre, pagina_portada(modelo, matriz)),
        "mapa.html": (f"El mapa original · {nombre}", pagina_mapa(datos_mapa, areas)),
        "validacion.html": (f"Validación · {nombre}", pagina_validacion(matriz)),
        "demostracion.html": (f"Demostración · {nombre}", pagina_demostracion(modelo)),
        "cumplimiento.html": (f"Cumplimiento · {nombre}", pagina_cumplimiento(cumplimiento)),
        "aportes.html": (f"Aportes · {nombre}", pagina_aportes()),
    }

    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "activos").mkdir(parents=True)
    for css in sorted((SITIO / "activos").glob("*.css")):
        shutil.copy2(css, DIST / "activos" / css.name)
    for archivo, (titulo, contenido) in paginas.items():
        canonica = BASE_URL if archivo == "index.html" else BASE_URL + archivo
        salida = render(plantilla, titulo, desc, canonica, archivo, contenido, fecha)
        (DIST / archivo).write_text(salida, encoding="utf-8")
        print(f"generada {archivo} ({len(salida)} bytes)")
    print(f"matriz: {'incluida' if matriz else 'NO encontrada (sección en construcción)'}")
    print(f"áreas del mapa: {len(areas)}; entradas: {sum(a['total'] for a in areas)}")


if __name__ == "__main__":
    main()
