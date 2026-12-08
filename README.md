# vale-espanol

Reglas de [Vale](https://vale.sh) para documentación de software en español.

Un corrector ortográfico no ve si un texto mezcla el tú con el usted, si escribe «librería» cuando el glosario del proyecto dice «biblioteca», o si pone «pod» y «Pod» en la misma página. Este paquete revisa eso: tratamiento, términos del glosario y calcos del inglés.

Estado: versión 0, en pruebas.

## Qué marca

El paquete lleva una base y varios estilos que se activan por separado.

| Estilo | Para quién | Qué marca |
|---|---|---|
| `Espanol` | Cualquier proyecto | Tú y usted mezclados en un mismo fichero. Calcos del inglés («librería», «soportar», «remover», «asumir que»). Relleno («cabe mencionar que», «por favor»). «y/o». Verbos ocultos («hacer uso de»). «el mismo» como pronombre. Títulos con mayúsculas al estilo inglés. |
| `EspanolTu` | Proyectos que tratan al lector de tú | Formas de usted: «Consulte», «asegúrese», «haga clic». |
| `EspanolUsted` | Proyectos que tratan al lector de usted | Formas de tú: «puedes», «asegúrate», «tu». |
| `EspanolKubernetes` | Documentación de Kubernetes en español | Su glosario: «archivo» y no «fichero», «Pod» con mayúscula. |
| `EspanolMDN` | MDN en español | Su guía: «Véase también», «detector de eventos», «manejador de eventos». |
| `EspanolOTel` | OpenTelemetry en español | Su glosario: «Collector» y «Exporter» sin traducir. |

Todas las reglas tienen nivel `suggestion`: avisan, no bloquean.

Los anglicismos habituales del software (endpoint, token, commit, framework…) no se marcan.

## Qué no hace

- No revisa ortografía ni gramática. Para eso, usa un corrector como LanguageTool. Las dos herramientas se complementan: en nuestra medida, solo 2 de 203 avisos coincidían.
- No marca la pasiva con «se» ni la pasiva con «ser». El analizador de Vale no distingue la pasiva refleja del reflexivo, y las guías de estilo no las prohíben.
- No decide el tratamiento por ti. Marca la mezcla, y tú eliges si el proyecto va de tú o de usted.

## Instalar

Hace falta Vale 3.30.0 o posterior.

Mientras el paquete no esté publicado, copia las carpetas de `Espanol/styles/` en la carpeta de estilos de tu proyecto (la que indica `StylesPath`).

Después, en tu `.vale.ini`:

```ini
StylesPath = styles
MinAlertLevel = suggestion
Lang = es
Vocab = Espanol

[*.md]
BasedOnStyles = Espanol
```

`Lang = es` hace que Vale use su modelo del español. `vale sync` lo descarga la primera vez (1,3 MB).

```sh
vale sync
vale docs/
```

## Configurar el tratamiento

Por defecto, `Espanol.Tratamiento` se queda con el tratamiento que cada fichero usa primero y marca el otro.

Si tu proyecto tiene una norma, activa el estilo de esa norma y apaga la regla general, para no ver el mismo aviso dos veces:

```ini
[*.md]
BasedOnStyles = Espanol, EspanolTu
Espanol.Tratamiento = NO
```

Para un proyecto de usted, cambia `EspanolTu` por `EspanolUsted`.

## Texto que no es prosa

Los shortcodes de Hugo y las macros de MDN no son prosa. Para que Vale no los lea:

```ini
TokenIgnores = (\{\{[<%].*?[%>]\}\}), (\{\{[^}]*\}\})
```

## Cómo se ha medido

Las reglas se escribieron con 40 ficheros de documentación real de 7 proyectos (Kubernetes, MDN, OpenTelemetry, React, Python, FacturAPI y datos.gob.es). Después se midieron sobre otros 25 ficheros de los mismos proyectos, que no se habían mirado al escribirlas.

Resultado en esos 25 ficheros (41.500 palabras): 203 avisos. De ellos, 199 correctos, 2 dudosos y 2 falsos.

Límites de esta medida:
- Los avisos los juzgó quien escribió las reglas. No es una revisión independiente.
- Mide si lo que el paquete marca es correcto. No mide lo que deja pasar.

El corpus, con el origen y la licencia de cada fichero, está en `pruebas/`. El método está en `pruebas/README.md`.

## Estructura

- `Espanol/`: el paquete que se distribuye.
  - `styles/Espanol*/`: las reglas. Cada fichero lleva sus casos de prueba.
  - `styles/config/vocabularies/Espanol/`: términos aceptados y rechazados.
- `fixtures/`: un texto con problemas y su versión limpia, que no debe dar avisos.
- `pruebas/`: el corpus y los scripts de medida.

## Probar las reglas

```sh
vale test Espanol/styles
vale fixtures/page.md
vale fixtures/clean/page.md
```

## Proponer una regla o avisar de un falso aviso

Abre un issue con la frase que da el aviso (o la que debería darlo) y, si la hay, la norma de tu proyecto que lo justifica. Una regla nueva entra con sus casos de prueba y con el recuento de avisos sobre el corpus.

## Licencia

MIT. Ver `LICENSE`.

Los textos del corpus (`pruebas/`) conservan la licencia de su proyecto de origen, que figura al pie de cada fichero.
