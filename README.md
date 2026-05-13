# The Bamberg Survey of Language Variation and Change Database


[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20157295.svg)](https://doi.org/10.5281/zenodo.20157295)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

---

## About

The Bamberg Survey of Language Variation and Change (BSLVC) is a digital database of lexical and grammatical preferences of speakers of different varieties of English. The BSLVC project was initiated in 2008 with a focus on language contact between English and Romance languages. The focus has since expanded to include other places where English is used as a first language (English as a native language, ENL), including England, Wales, Scotland, Ireland, Australia, Puerto Rico and the USA, as well as regions where English is spoken as a second language (English as a second language, ESL, e.g. Malta, Gibraltar, Puerto Rico) or as a foreign language (English as a foreign language, EFL, including Germany, Slovenia and Sweden).

The questionnaire consists of three parts:

The first part collects socio-demographic data of the participants (including age, gender, educational and professional background). 

The second part investigates lexical preferences for British-American (near-)synonyms (e.g. pavement-sidewalk, diapers-nappies). 

The third part collects usage ratings for 345 sentences (138 spoken, 207 written). In the spoken section, participants listen to recorded sentences read aloud by a native speaker of the target variety. Both the spoken and written stimuli are presented in two distinct contextual settings that reflect different levels of formality:

(i) an informal conversation among friends

(ii) a formal email to a former teacher

The sentences include a wide range of grammatical features such as double comparatives, zero marking of third-person singular, and sentence-final but, ensuring that the database can support a diverse array of linguistic research questions. The BSLVC database can then provide quantitative information on the distribution of a feature and reveal social (e.g. age, gender) and stylistic aspects. The form of rating task used in the questionnaire yields data on an ordinal, Likert-type response scale.

Key figures (current release):

| Dimension | Count |
|---|---|
| Participants | 6,559 |
| Varieties | 85 |
| Lexical items | 68 |
| Grammar items – spoken | 138 |
| Grammar items – written | 207 |

More information can be found in `BSLVC_overview.txt`. 
---

## Links

- **Project Website**: [https://www.uni-bamberg.de/en/eng-ling/forschung/the-bslvc-project-dfg-funded/](https://www.uni-bamberg.de/en/eng-ling/forschung/the-bslvc-project-dfg-funded/)
- **Interactive dashboard**: [https://bslvc.uni-bamberg.de/](https://bslvc.uni-bamberg.de/)
- **Data pipeline repository** (xlsx → SQLite): [https://github.com/vetterf/bslvc-data-pipeline](https://github.com/vetterf/bslvc-data-pipeline)
- **Additional resources repository** [https://github.com/vetterf/bslvc-resources](https://github.com/vetterf/bslvc-resources): 

---

## Repository files

### Core database

| File | Description |
|---|---|
| `BSLVC_sqlite.db` | SQLite database containing all data tables, item metadata (`bslvc_meta`, `LexicalColumns`), participant information (`Informants`), and database versioning (`DatabaseMetadata`). All other files are exports derived from this file. |

### Full-dataset exports

| File | Description |
|---|---|
| `BSLVC_ALL.csv` | All participants and all variables (lexical + grammar), semicolon-delimited, UTF-8. |
| `BSLVC_ALL.rds` | R binary format of `BSLVC_ALL.csv`. |

### Socio-demographic data exports

| File | Description |
|---|---|
| `Informants.csv` | Socio-demographic data of participants, semicolon-delimited, UTF-8. |
| `Informants.rds` | R binary format of `Informants.csv`. |

### Lexical sub-corpus exports

| File | Description |
|---|---|
| `BSLVC_LEXICAL.csv` | Participants and lexical item responses only. |
| `BSLVC_LEXICAL.rds` | R binary format of `BSLVC_LEXICAL.csv`. |
| `BSLVC_LEXICAL_IMPUTED.rds` | Lexical data with missing values imputed (R binary). |

### Grammar sub-corpus exports

| File | Description |
|---|---|
| `BSLVC_GRAMMAR.csv` | Participants with at least one grammar response, grammar items only. |
| `BSLVC_GRAMMAR.rds` | R binary format of `BSLVC_GRAMMAR.csv`. |
| `BSLVC_GRAMMAR_IMPUTED.rds` | Grammar data with missing values imputed (R binary). |

### Grammar modality exports

| File | Description |
|---|---|
| `BSLVC_SPOKEN.csv` | Spoken grammar items only. |
| `BSLVC_SPOKEN.rds` | R binary format of `BSLVC_SPOKEN.csv`. |
| `BSLVC_WRITTEN.csv` | Written grammar items only. |
| `BSLVC_WRITTEN.rds` | R binary format of `BSLVC_WRITTEN.csv`. |

### Utilities

| File | Description |
|---|---|
| `generate_overview.py` | Python script that reads `BSLVC_sqlite.db` and writes a human-readable summary to `BSLVC_overview.txt`. Run with `python generate_overview.py --help`. |
| `BSLVC_overview.txt` | Auto-generated plain-text overview of the current database release (participant counts, variety breakdown, item counts, version). |
| `Feature_Overview_BSLVC.xlsx` | Overview of all grammatical stimuli plus grouping and eWAVE mappings. |
| `Column_Overview.csv` | Overview of all columns in the database. | 
| `Lexical_Columns.csv` | Overview of all lexical items. |

---

## How to cite

If you use this database in your research, please cite it as follows.

> Krug, Manfred, & Fabian Vetter. 2026. *The Bamberg Survey of Language Variation and Change*. Zenodo. DOI: 10.5281/zenodo.20157295

### BibTeX

```bibtex
@dataset{krug_vetter_bslvc,
  author    = {Krug, Manfred, and Vetter, Fabian},
  title     = {{The Bamberg Survey of Language Variation and Change}},
  year      = {2026},
  publisher = {Zenodo},
  version   = {1.0},
  doi       = {10.5281/zenodo.20157295}
}
```

---

## License

This database is released under the [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE) license.

You are free to share and adapt the data for any purpose, provided you give appropriate credit to the authors.

---

## Authors

- **Manfred Krug** – University of Bamberg | https://www.uni-bamberg.de/en/eng-ling/staff/krug/ | https://orcid.org/0000-0002-9508-8468
- **Fabian Vetter** – University of Bamberg | https://www.uni-bamberg.de/en/eng-ling/staff/fabian-vetter/ | https://orcid.org/0000-0002-3654-5489

## Funding institutions & grants

- University of Bamberg
- Bavarian Ministry of Science and the Arts
- Spanish Ministry of Education and Science & European Regional Development Fund (ERDF), grant: HUM2007 -60706/FILO
- Deutsche Forschungsgemeinschaft, grant: 548274092

