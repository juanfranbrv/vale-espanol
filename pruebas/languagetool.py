"""Pasa LanguageTool (API pública, sin cuenta ni clave) sobre el corpus, como referencia.

Uso: python -I pruebas/languagetool.py pruebas

- Envía el texto por trozos a https://api.languagetool.org/v2/check con language=es.
- El marcado (bloques de código, código en línea, cabecera YAML, etiquetas, URL) va
  como «markup»: LanguageTool no lo revisa y las posiciones siguen siendo las del fichero.
- Respeta los límites del plan gratis: 20 peticiones y 75.000 caracteres por minuto.
- Guarda un JSON por fichero en referencia-languagetool/<parte>/ (se puede reanudar)
  y un RESUMEN.md con los recuentos. No imprime texto del corpus.
"""
import collections
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.languagetool.org/v2/check"
TROZO = 6000          # caracteres del fichero por petición
CHARS_MIN = 60000     # margen bajo el límite de 75.000
NIVEL = os.environ.get("LT_NIVEL", "")      # "picky" activa las reglas estrictas
MODO = "modo «" + NIVEL + "»" if NIVEL else "reglas por defecto (sin modo «picky»)"
PARTES = os.environ.get("LT_PARTES", "trabajo,apartado").split(",")
PAUSA_MIN = 3.5       # margen bajo el límite de 20 peticiones por minuto

EN_LINEA = re.compile(
    r"`[^`\n]+`"                    # código en línea
    r"|<!--.*?-->"                  # comentarios HTML
    r"|\{/\*.*?\*/\}"               # comentarios MDX
    r"|\{\{.*?\}\}"                 # macros de MDN y shortcodes de Hugo
    r"|</?[A-Za-z][^>\n]*>"         # etiquetas HTML y JSX
    r"|\]\([^)\n]*\)"               # destino de un enlace
    r"|!?\["                        # apertura de enlace o imagen
    r"|\*\*|__|(?<!\w)[*_]|[*_](?!\w)"  # énfasis
    r"|^\s{0,3}#{1,6}\s"            # marca de título
    r"|^\s{0,3}(?:[-*+]|\d+\.)\s"   # marca de lista
    r"|^\s{0,3}>\s?",               # cita
    re.M | re.S,
)


def anotar(texto):
    """Devuelve la lista de anotaciones {text} / {markup} que entiende LanguageTool."""
    partes, en_valla, en_cabecera = [], False, False
    lineas = texto.splitlines(keepends=True)
    for n, linea in enumerate(lineas):
        s = linea.strip()
        if n == 0 and s == "---":
            en_cabecera = True
            partes.append(("m", linea))
            continue
        if en_cabecera:
            partes.append(("m", linea))
            if s in ("---", "..."):
                en_cabecera = False
            continue
        if s.startswith("```") or s.startswith("~~~"):
            en_valla = not en_valla
            partes.append(("m", linea))
            continue
        if en_valla or linea.startswith("    ") or s.startswith("<!--") or s.startswith("|"):
            partes.append(("m", linea))
            continue
        pos = 0
        for m in EN_LINEA.finditer(linea):
            if m.start() > pos:
                partes.append(("t", linea[pos:m.start()]))
            partes.append(("c" if m.group().startswith("`") else "m", m.group()))
            pos = m.end()
        if pos < len(linea):
            partes.append(("t", linea[pos:]))
    return partes


def trozos(partes):
    """Agrupa las anotaciones en trozos de unos TROZO caracteres, cortando en fin de línea."""
    actual, tam = [], 0
    for tipo, txt in partes:
        actual.append((tipo, txt))
        tam += len(txt)
        if tam >= TROZO and txt.endswith("\n"):
            yield actual, tam
            actual, tam = [], 0
    if actual:
        yield actual, tam


def pedir(partes):
    anot = []
    for tipo, txt in partes:
        if tipo == "t":
            anot.append({"text": txt})
        elif tipo == "c":   # el código en línea cuenta como un nombre, para no romper la frase
            anot.append({"markup": txt, "interpretAs": "X"})
        else:
            anot.append({"markup": txt, "interpretAs": "\n" if txt.endswith("\n") else ""})
    campos = {"language": "es", "data": json.dumps({"annotation": anot})}
    if NIVEL:
        campos["level"] = NIVEL
    cuerpo = urllib.parse.urlencode(campos).encode()
    for intento in range(6):
        try:
            req = urllib.request.Request(API, data=cuerpo, headers={"User-Agent": "corpus-baseline-script"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except Exception as e:  # límite superado o error de red: esperar y repetir
            print("   reintento", intento + 1, type(e).__name__, getattr(e, "code", ""), flush=True)
            time.sleep(65)
    raise SystemExit("LanguageTool no responde")


def revisar(fichero):
    texto = fichero.read_text(encoding="utf-8")
    lineas_ini = [0]
    for l in texto.splitlines(keepends=True):
        lineas_ini.append(lineas_ini[-1] + len(l))
    avisos, base, version = [], 0, ""
    for partes, tam in trozos(anotar(texto)):
        t0 = time.time()
        if any(t == "t" and x.strip() for t, x in partes):
            r = pedir(partes)
            version = r.get("software", {}).get("version", "")
            for m in r["matches"]:
                off = base + m["offset"]
                linea = max(i for i, ini in enumerate(lineas_ini) if ini <= off)
                avisos.append({
                    "linea": linea + 1, "columna": off - lineas_ini[linea] + 1,
                    "regla": m["rule"]["id"], "categoria": m["rule"]["category"]["id"],
                    "tipo": m["rule"].get("issueType", ""), "mensaje": m["message"],
                    "texto": texto[off:off + m["length"]],
                })
            time.sleep(max(PAUSA_MIN, tam / CHARS_MIN * 60) - min(time.time() - t0, PAUSA_MIN))
        base += tam
    prosa = "".join(x for t, x in anotar(texto) if t == "t")
    return {"fichero": fichero.name, "palabras_prosa": len(prosa.split()), "version": version, "avisos": avisos}


def main(raiz):
    raiz = Path(raiz)
    salida = raiz / ("referencia-languagetool" + ("-" + NIVEL if NIVEL else ""))
    datos = {}
    for parte in PARTES:
        (salida / parte).mkdir(parents=True, exist_ok=True)
        datos[parte] = []
        for f in sorted((raiz / parte).glob("*--*.md")):
            dest = salida / parte / (f.stem + ".json")
            if not dest.exists():
                res = revisar(f)
                dest.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
                print(parte, f.name, len(res["avisos"]), "avisos", flush=True)
            datos[parte].append(json.loads(dest.read_text(encoding="utf-8")))
    resumen(salida, datos)


def resumen(salida, datos):
    L = ["# LanguageTool sobre el corpus (referencia)", ""]
    version = next((d["version"] for ds in datos.values() for d in ds if d["version"]), "?")
    L += [f"API pública `{API}`, `language=es`, versión {version}, {MODO}.",
          "El marcado y el código no se envían como texto. «Palabras» cuenta solo la prosa enviada.", ""]
    for parte, ds in datos.items():
        pal = sum(d["palabras_prosa"] for d in ds)
        av = [a for d in ds for a in d["avisos"]]
        L += [f"## `{parte}/`", "", f"{len(ds)} ficheros, {pal} palabras de prosa, {len(av)} avisos "
              f"({1000 * len(av) / max(pal, 1):.1f} por 1000 palabras).", "",
              "| Proyecto | Palabras | Avisos | Por 1000 palabras |", "|---|---|---|---|"]
        for proy in sorted({d["fichero"].split("--")[0] for d in ds}):
            p = sum(d["palabras_prosa"] for d in ds if d["fichero"].startswith(proy + "--"))
            n = sum(len(d["avisos"]) for d in ds if d["fichero"].startswith(proy + "--"))
            L.append(f"| {proy} | {p} | {n} | {1000 * n / max(p, 1):.1f} |")
        L += ["", "| Categoría | Avisos | % |", "|---|---|---|"]
        for c, n in collections.Counter(a["categoria"] for a in av).most_common():
            L.append(f"| {c} | {n} | {100 * n / max(len(av), 1):.0f} |")
        L += ["", "| Regla (las 15 con más avisos) | Categoría | Avisos |", "|---|---|---|"]
        for (r, c), n in collections.Counter((a["regla"], a["categoria"]) for a in av).most_common(15):
            L.append(f"| {r} | {c} | {n} |")
        L.append("")
    (salida / "RESUMEN.md").write_text("\n".join(L), encoding="utf-8", newline="\n")
    print("resumen escrito")


if __name__ == "__main__":
    main(sys.argv[1])
