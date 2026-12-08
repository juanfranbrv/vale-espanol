"""Reúne el corpus de pruebas. Uso: python -I corpus.py <carpeta pruebas> [proyecto ...]

Sin proyectos, los baja todos. Con proyectos (react, mdn, otel, python, kubernetes),
solo esos: los ficheros de los demás no se tocan.

Selección determinista: los candidatos de cada proyecto se ordenan por el
SHA-1 de su ruta. Los 6 primeros van a trabajo/ y los 4 siguientes a apartado/.
No imprime el contenido de ningún fichero.
"""
import hashlib
import json
import re
import sys
import urllib.request
from pathlib import Path

N_TRABAJO, N_APARTADO = 6, 4
MIN_B, MAX_B = 5_000, 40_000

PROYECTOS = [
    {
        "id": "react", "repo": "reactjs/es.react.dev", "rama": "main",
        "raices": ["src/content/learn", "src/content/reference/react"],
        "ext": ".md", "licencia": "CC BY 4.0",
        "url_licencia": "https://github.com/reactjs/es.react.dev/blob/main/LICENSE-DOCS.md",
    },
    {
        "id": "mdn", "repo": "mdn/translated-content", "rama": "main",
        "raices": ["files/es/web/javascript/guide", "files/es/learn_web_development/core",
                   "files/es/web/http/guides", "files/es/web/css/guides"],
        "ext": ".md", "licencia": "CC BY-SA 2.5",
        "url_licencia": "https://github.com/mdn/translated-content/blob/main/LICENSE.md",
    },
    {
        "id": "otel", "repo": "open-telemetry/opentelemetry.io", "rama": "main",
        "raices": ["content/es/docs"],
        "ext": ".md", "licencia": "CC BY 4.0",
        "url_licencia": "https://github.com/open-telemetry/opentelemetry.io/blob/main/LICENSE",
    },
    {
        "id": "kubernetes", "repo": "kubernetes/website", "rama": "main", "base": "content/es",
        "raices": ["content/es/docs"],
        "ext": ".md", "licencia": "CC BY 4.0",
        "url_licencia": "https://github.com/kubernetes/website/blob/main/LICENSE",
    },
    {   # Español de origen (no es traducción). Los .mdx se guardan como .md.
        "id": "facturapi", "repo": "FacturAPI/facturapi-docs", "rama": "main",
        "raices": ["website/docs"],
        "ext": (".md", ".mdx"), "licencia": "Apache 2.0",
        "url_licencia": "https://github.com/FacturAPI/facturapi-docs/blob/main/LICENSE",
    },
    {   # Español de origen. Pocos ficheros: 4 de trabajo y 2 apartados.
        "id": "datosgobes", "repo": "datosgobes/DCAT-AP-ES", "rama": "main",
        "raices": ["docs", "tests", "shacl"], "excluye": (".en.md", "CHANGELOG.md"),
        "n_trabajo": 4, "n_apartado": 2,
        "ext": ".md", "licencia": "CC BY 4.0",
        "url_licencia": "https://github.com/datosgobes/DCAT-AP-ES/blob/main/LICENSE",
    },
    {
        "id": "python", "repo": "python/python-docs-es", "rama": "3.14",
        "raices": ["tutorial", "howto", "using", "faq"],
        "ext": ".po", "licencia": "PSF License Version 2 (ejemplos: Zero-Clause BSD)",
        "url_licencia": "https://docs.python.org/es/3/license.html",
    },
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "corpus-script"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def api(path):
    import subprocess
    return json.loads(subprocess.run(["gh", "api", "repos/" + path], capture_output=True, check=True).stdout)


def rst_a_md(t):
    """Marcado en línea de reST a Markdown, para que Vale no lea el código como prosa."""
    t = re.sub(r":[a-zA-Z:+-]+:`~?([^`<]+?)(?:\s*<[^`>]*>)?`", r"`\1`", t)
    t = re.sub(r"`([^`<]+?)\s*<([^`>]+)>`__?", r"[\1](\2)", t)
    t = re.sub(r"``(.+?)``", r"`\1`", t)
    t = re.sub(r"`([^`]+)`_", r"\1", t)
    t = re.sub(r"\|([^|\s]+)\|", r"\1", t)
    return t


def subtree(repo, commit, raiz):
    """Lista (ruta, tamaño) bajo `raiz`, bajando por el árbol sin pedir el repo entero."""
    sha = commit
    for parte in raiz.split("/"):
        hijos = api(f"{repo}/git/trees/{sha}")["tree"]
        sig = [h for h in hijos if h["path"] == parte and h["type"] == "tree"]
        if not sig:
            return []
        sha = sig[0]["sha"]
    t = api(f"{repo}/git/trees/{sha}?recursive=1")
    return [(raiz + "/" + x["path"], x.get("size", 0)) for x in t["tree"] if x["type"] == "blob"]


def po_a_texto(po):
    """Saca los msgstr no vacíos y no dudosos (fuzzy) de un .po, un párrafo por entrada."""
    parrafos = []
    for bloque in re.split(r"\n\s*\n", po):
        if "#, fuzzy" in bloque or "#~" in bloque:
            continue
        m = re.search(r'^msgstr ((?:".*"\s*\n?)+)', bloque + "\n", re.M)
        mi = re.search(r'^msgid ((?:".*"\s*\n?)+)', bloque + "\n", re.M)
        if not m or not mi:
            continue
        une = lambda s: "".join(re.findall(r'"(.*)"', s))
        if not une(mi.group(1)):
            continue  # cabecera
        txt = une(m.group(1)).replace('\\"', '"').replace("\\n", "\n").replace("\\\\", "\\")
        if txt.strip():
            parrafos.append(txt.strip())
    return "\n\n".join(parrafos) + "\n"


def main(dest, solo=()):
    dest = Path(dest)
    for p in PROYECTOS:
        if solo and p["id"] not in solo:
            continue
        commit = api(f"{p['repo']}/commits/{p['rama']}")["sha"]
        cand = []
        for raiz in p["raices"]:
            cand += [(r, s) for r, s in subtree(p["repo"], commit, raiz)
                     if r.endswith(p["ext"]) and not r.endswith(p.get("excluye", ("#",))) and MIN_B <= s <= MAX_B * (4 if p["ext"] == ".po" else 1)]
        cand.sort(key=lambda c: hashlib.sha1(c[0].encode()).hexdigest())
        print(p["id"], "commit", commit[:10], "candidatos", len(cand))
        i = -1
        for ruta, _ in cand:
            n_t, n_a = p.get("n_trabajo", N_TRABAJO), p.get("n_apartado", N_APARTADO)
            if i + 1 >= n_t + n_a:
                break
            bruto = get(f"https://raw.githubusercontent.com/{p['repo']}/{commit}/{ruta}").decode("utf-8")
            # Un .po con poca traducción no sirve: se salta y se pasa al siguiente candidato.
            if p["ext"] == ".po" and len(po_a_texto(bruto).split()) < 1000:
                print("  saltado (menos de 1000 palabras traducidas):", ruta)
                continue
            i += 1
            parte = "trabajo" if i < n_t else "apartado"
            enlace = f"https://github.com/{p['repo']}/blob/{commit}/{ruta}"
            base = re.sub(r"[^a-zA-Z0-9]+", "-", ruta.rsplit(".", 1)[0]).strip("-")
            for raiz in p["raices"]:
                pref = re.sub(r"[^a-zA-Z0-9]+", "-", raiz)
                if base.startswith(pref):
                    base = raiz.split("/")[-1] + base[len(pref):]
            if p["ext"] == ".po":
                texto = rst_a_md(po_a_texto(bruto))
                nombre = f"{p['id']}--{base}.md"
                pie = (f"\n<!-- Fuente: {enlace}\n     Proyecto: {p['repo']} (commit {commit[:10]}).\n"
                       f"     Licencia: {p['licencia']}, {p['url_licencia']}\n"
                       f"     Cambios: texto de los msgstr del fichero .po, un párrafo por entrada, sin las entradas "
                       f"vacías ni las dudosas (fuzzy). El marcado en línea de reST pasa a Markdown. -->\n")
            else:
                texto = bruto if bruto.endswith("\n") else bruto + "\n"
                nombre = f"{p['id']}--{base}.md"
                pie = (f"\n<!-- Fuente: {enlace}\n     Proyecto: {p['repo']} (commit {commit[:10]}).\n"
                       f"     Licencia: {p['licencia']}, {p['url_licencia']}\n"
                       f"     Cambios: ninguno, salvo este comentario. -->\n")
            (dest / parte / nombre).write_text(texto + pie, encoding="utf-8", newline="\n")
    fuentes(dest)


def fuentes(dest):
    """Escribe FUENTES.md de cada parte a partir del comentario final de cada fichero."""
    for parte in ("trabajo", "apartado"):
        fs = []
        for f in sorted((dest / parte).glob("*--*.md")):
            t = f.read_text(encoding="utf-8")
            texto, pie = t[: t.rindex("<!-- Fuente:")], t[t.rindex("<!-- Fuente:"):]
            enlace = re.search(r"Fuente: (\S+)", pie).group(1)
            repo = re.search(r"Proyecto: (\S+)", pie).group(1)
            lic, ul = re.search(r"Licencia: (.+), (https\S+)", pie).groups()
            fs.append((f.name, repo, enlace, lic, ul, len(texto.split())))
        total = sum(f[5] for f in fs)
        lineas = [f"# Fuentes de `{parte}/`", "",
                  f"{len(fs)} ficheros, unas {total} palabras (con marcado y bloques de código).", "",
                  "| Fichero | Proyecto | Original | Licencia | Palabras |", "|---|---|---|---|---|"]
        lineas += [f"| `{n}` | {r} | [enlace]({e}) | [{l}]({ul}) | {w} |" for n, r, e, l, ul, w in fs]
        (dest / parte / "FUENTES.md").write_text("\n".join(lineas) + "\n", encoding="utf-8", newline="\n")
        print(parte, len(fs), "ficheros", total, "palabras")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
