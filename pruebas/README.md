# Corpus de prueba

Textos reales de documentación de software en español, para medir las reglas.

- `trabajo/`: 40 ficheros, unas 104.000 palabras. Se miran para escribir y ajustar las reglas.
- `apartado/`: 25 ficheros, unas 60.000 palabras. No se miran hasta la medición final (tarea 6 del PLAN). Sirven para saber si las reglas funcionan en textos nuevos.
- `referencia-languagetool/`: avisos de LanguageTool sobre los dos conjuntos. `RESUMEN.md` tiene los recuentos. Los JSON de `apartado/` tampoco se miran antes de la tarea 6.

## Fuentes

| Proyecto | Repositorio | Qué se toma | Licencia |
|---|---|---|---|
| React en español | reactjs/es.react.dev | `src/content/learn` y `src/content/reference/react` | CC BY 4.0 |
| MDN | mdn/translated-content | `files/es`: guías de JavaScript, HTTP y CSS, y el curso básico | CC BY-SA 2.5 |
| OpenTelemetry | open-telemetry/opentelemetry.io | `content/es/docs` | CC BY 4.0 |
| Kubernetes | kubernetes/website | `content/es/docs` | CC BY 4.0 |
| FacturAPI | FacturAPI/facturapi-docs | `website/docs`. Español de origen, no traducción | Apache 2.0 |
| datosgobes | datosgobes/DCAT-AP-ES | `docs`, `tests` y `shacl`. Español de origen. 4 ficheros de trabajo y 1 apartado | CC BY 4.0 |
| Python | python/python-docs-es | `tutorial`, `howto`, `using` y `faq` (ficheros `.po`) | PSF License Version 2 |

Cada fichero termina con un comentario que dice de dónde sale: el enlace al original en un commit fijo, la licencia y los cambios. `FUENTES.md`, en cada carpeta, tiene la lista completa.

elementary OS queda fuera: su documentación (`elementary/docs`) está solo en inglés y no declara licencia.

## Cómo se eligieron los ficheros

`corpus.py` los elige sin intervención humana, para no sesgar la medición:

1. Lista los ficheros de cada proyecto de entre 5 y 40 KB (hasta 160 KB en los `.po`).
2. Los ordena por el SHA-1 de su ruta.
3. Los 6 primeros van a `trabajo/` y los 4 siguientes a `apartado/`.

En Python, el script salta los `.po` con menos de 1.000 palabras traducidas. De cada `.po` guarda solo las traducciones (`msgstr`), un párrafo por entrada, sin las entradas vacías ni las dudosas (`fuzzy`), y pasa el marcado en línea de reST a Markdown. Los ficheros de los otros proyectos se guardan sin cambios. Los `.mdx` de FacturAPI se guardan con extensión `.md`.

## Repetir

```powershell
python -I pruebas/corpus.py pruebas            # todos los proyectos
python -I pruebas/corpus.py pruebas kubernetes # solo uno
python -I pruebas/languagetool.py pruebas
```

`corpus.py` usa `gh api` y toma el último commit de cada proyecto, así que una ejecución nueva puede dar otros ficheros. `languagetool.py` usa la API pública de LanguageTool, sin cuenta ni clave, y tarda unos 15 minutos por los límites del plan gratis.
