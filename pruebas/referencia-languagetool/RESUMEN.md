# LanguageTool sobre el corpus (referencia)

API pública `https://api.languagetool.org/v2/check`, `language=es`, versión 6.9-SNAPSHOT, reglas por defecto (sin modo «picky»).
El marcado y el código no se envían como texto. «Palabras» cuenta solo la prosa enviada.

## `trabajo/`

40 ficheros, 75065 palabras de prosa, 4369 avisos (58.2 por 1000 palabras).

| Proyecto | Palabras | Avisos | Por 1000 palabras |
|---|---|---|---|
| datosgobes | 3507 | 378 | 107.8 |
| facturapi | 2745 | 142 | 51.7 |
| kubernetes | 13668 | 1043 | 76.3 |
| mdn | 12749 | 343 | 26.9 |
| otel | 6221 | 505 | 81.2 |
| python | 27514 | 1736 | 63.1 |
| react | 8661 | 222 | 25.6 |

| Categoría | Avisos | % |
|---|---|---|
| TYPOS | 2850 | 65 |
| TYPOGRAPHY | 849 | 19 |
| PUNCTUATION | 245 | 6 |
| AGREEMENT_NOUNS | 108 | 2 |
| DIACRITICS | 79 | 2 |
| CASING | 77 | 2 |
| MISSPELLING | 73 | 2 |
| CAMBIOS_NORMA | 42 | 1 |
| MISC | 19 | 0 |
| INCORRECT_EXPRESSIONS | 9 | 0 |
| GRAMMAR | 8 | 0 |
| LANGUAGE_VARIANTS | 4 | 0 |
| REPETITIONS | 2 | 0 |
| MULTITOKEN_SPELLING | 2 | 0 |
| AGREEMENT_VERBS | 1 | 0 |
| CONFUSIONS | 1 | 0 |

| Regla (las 15 con más avisos) | Categoría | Avisos |
|---|---|---|
| MORFOLOGIK_RULE_ES | TYPOS | 2844 |
| WHITESPACE_RULE | TYPOGRAPHY | 462 |
| ES_UNPAIRED_BRACKETS | PUNCTUATION | 190 |
| ESPACIO_DESPUES_DE_PUNTO | TYPOGRAPHY | 179 |
| COMMA_PARENTHESIS_WHITESPACE | TYPOGRAPHY | 125 |
| AGREEMENT_DET_NOUN | AGREEMENT_NOUNS | 85 |
| UPPERCASE_SENTENCE_START | CASING | 75 |
| INCORRECT_SPACES | TYPOGRAPHY | 43 |
| SOLO | CAMBIOS_NORMA | 32 |
| SIGLAS | MISSPELLING | 30 |
| EL_TILDE | DIACRITICS | 23 |
| SPANISH_WORD_REPEAT_RULE | MISC | 19 |
| CAPITALIZATION_AFTER_QUESTION_MARK | TYPOGRAPHY | 16 |
| ES_QUESTION_MARK | TYPOGRAPHY | 14 |
| COMMA_PERO | PUNCTUATION | 14 |

## `apartado/`

25 ficheros, 41512 palabras de prosa, 2776 avisos (66.9 por 1000 palabras).

| Proyecto | Palabras | Avisos | Por 1000 palabras |
|---|---|---|---|
| datosgobes | 446 | 46 | 103.1 |
| facturapi | 1083 | 47 | 43.4 |
| kubernetes | 8456 | 685 | 81.0 |
| mdn | 7966 | 328 | 41.2 |
| otel | 8020 | 390 | 48.6 |
| python | 9586 | 1070 | 111.6 |
| react | 5955 | 210 | 35.3 |

| Categoría | Avisos | % |
|---|---|---|
| TYPOS | 2190 | 79 |
| TYPOGRAPHY | 197 | 7 |
| PUNCTUATION | 167 | 6 |
| MISSPELLING | 65 | 2 |
| DIACRITICS | 50 | 2 |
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
| ES_UNPAIRED_BRACKETS | PUNCTUATION | 118 |
| WHITESPACE_RULE | TYPOGRAPHY | 108 |
| SIGLAS | MISSPELLING | 44 |
| ESPACIO_DESPUES_DE_PUNTO | TYPOGRAPHY | 41 |
| COMMA_PARENTHESIS_WHITESPACE | TYPOGRAPHY | 31 |
| UPPERCASE_SENTENCE_START | CASING | 27 |
| SPANISH_WORD_REPEAT_RULE | MISC | 24 |
| MISSING_POINT | PUNCTUATION | 14 |
| MAS | DIACRITICS | 12 |
| INCORRECT_SPACES | TYPOGRAPHY | 10 |
| SINGLE_CHARACTER | MISSPELLING | 9 |
| COMMA_PERO | PUNCTUATION | 8 |
| DOUBLE_PUNCTUATION | PUNCTUATION | 8 |
| COMMA_ADVERB | PUNCTUATION | 8 |
