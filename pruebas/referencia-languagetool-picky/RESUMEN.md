# LanguageTool sobre el corpus (referencia)

API pública `https://api.languagetool.org/v2/check`, `language=es`, versión 6.9-SNAPSHOT, modo «picky».
El marcado y el código no se envían como texto. «Palabras» cuenta solo la prosa enviada.

## `apartado/`

25 ficheros, 41512 palabras de prosa, 3328 avisos (80.2 por 1000 palabras).

| Proyecto | Palabras | Avisos | Por 1000 palabras |
|---|---|---|---|
| datosgobes | 446 | 47 | 105.4 |
| facturapi | 1083 | 66 | 60.9 |
| kubernetes | 8456 | 722 | 85.4 |
| mdn | 7966 | 381 | 47.8 |
| otel | 8020 | 400 | 49.9 |
| python | 9586 | 1459 | 152.2 |
| react | 5955 | 253 | 42.5 |

| Categoría | Avisos | % |
|---|---|---|
| TYPOS | 2190 | 66 |
| ACCURATE_TYPOGRAPHY | 524 | 16 |
| TYPOGRAPHY | 195 | 6 |
| PUNCTUATION | 167 | 5 |
| MISSPELLING | 65 | 2 |
| DIACRITICS | 50 | 2 |
| REPETITIONS_STYLE | 30 | 1 |
| CASING | 30 | 1 |
| AGREEMENT_NOUNS | 25 | 1 |
| MISC | 24 | 1 |
| GRAMMAR | 10 | 0 |
| CAMBIOS_NORMA | 9 | 0 |
| CONFUSIONS | 3 | 0 |
| INCORRECT_EXPRESSIONS | 2 | 0 |
| LANGUAGE_VARIANTS | 2 | 0 |
| AGREEMENT_VERBS | 1 | 0 |
| STYLE | 1 | 0 |

| Regla (las 15 con más avisos) | Categoría | Avisos |
|---|---|---|
| MORFOLOGIK_RULE_ES | TYPOS | 2186 |
| COMILLAS_TIPOGRAFICAS | ACCURATE_TYPOGRAPHY | 423 |
| ES_UNPAIRED_BRACKETS | PUNCTUATION | 118 |
| WHITESPACE_RULE | TYPOGRAPHY | 108 |
| GUION_LARGO | ACCURATE_TYPOGRAPHY | 83 |
| SIGLAS | MISSPELLING | 44 |
| ESPACIO_DESPUES_DE_PUNTO | TYPOGRAPHY | 41 |
| COMMA_PARENTHESIS_WHITESPACE | TYPOGRAPHY | 31 |
| UPPERCASE_SENTENCE_START | CASING | 27 |
| SPANISH_WORD_REPEAT_RULE | MISC | 24 |
| REP_CREAR | REPETITIONS_STYLE | 21 |
| PUNTOS_SUSPENSIVOS | ACCURATE_TYPOGRAPHY | 18 |
| MISSING_POINT | PUNCTUATION | 14 |
| MAS | DIACRITICS | 12 |
| SINGLE_CHARACTER | MISSPELLING | 9 |
