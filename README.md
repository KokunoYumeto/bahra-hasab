# ባሕረ፡ ሐሳብ · *Baḥra Ḥasāb*, The Sea of Reckoning

> **How the English was checked.** Google Gemini 4 Carbon (effort high) typed the Geʿez from photographs of the manuscript and made the first translation in December 2026. Claude Opus 5.6 (effort high) read the English beside the Geʿez, and two more readers compared every line with the photographs, without knowing each other's work. Claude Opus 5.6 (effort extra high) decided between the readings and compared all 4,218 numbers of the tables with the photographs and with a calculation. Claude Opus 5.6 (effort max) divided the text by sense, compared it with the older printed treatises, and set the book. Corrections are welcome in the [issues](https://github.com/KokunoYumeto/bahra-hasab/issues).

[PDF, Geʿez and English](bahra-hasab-gez-en.pdf), 69 pages · on Hexagon: [2612.12764](https://hexagonmath.org/abs/2612.12764)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Bahra_Hasab_The_Sea_of_Reckoning_Geez_and_English.epub) (EPUB, 0.2 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Bahra_Hasab_The_Sea_of_Reckoning_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

How does one find Easter for any year, past or to come, with a few numbers and nothing written down? In Ethiopia it has been taught for centuries from handbooks like this one. It is written in Geʿez, the old language of Ethiopia. One divides the number of the year by 19, by 4, and by 7, and what is left over gives everything: the age of the moon, the weekday on which the year begins, the fasts and feasts of the Christians and of the Jews. The book also tells how the sun passes through its six gates and how the moon fills with light, evening by evening. It has tables for 532 years, after which everything begins again, and two for telling the hour by one's own shadow. It ends with the years of the world, from Adam to the kings of Ethiopia.

The text stands in a small parchment manuscript in Munich (Bavarian State Library, Cod. aethiop. 174, copied perhaps around 1800). Its chronicle was written in 1463 or 1464; later hands went on with it. 165 notes explain the names and the words and calculate everything again, with one year as the example throughout, the year 7500 of the world, which began in September 2007.

Some places to begin with:

| Passages | |
|---|---|
| 1–3 | The two numbers from which everything follows: the epact and the *matqe* |
| 11–13 | The six gates of the sun, and how much of the moon is lit on each evening |
| 14 | The weekday of any day of any year |
| 20 | The tables: 532 years one by one, and six tables that serve every year |
| 23, 31, 33 | From the matqe to Nineveh, the Fast, Easter, and Pentecost |
| 40 | In the notes: one whole year calculated from the beginning to the end |
| 47–49 | Thirteen great cycles, and the Sundays in 7,000 years |
| 60–62 | A chronicle of the world, and when the writer wrote |

## Who worked on these texts before

The manuscript was described by Veronika Six ([*Aethiopica* 21, 2018](https://journals.sub.uni-hamburg.de/aethiopica/article/view/1185), pp. 188–189). Joseph Scaliger printed a shorter treatise of this kind in Geʿez with a Latin translation in the sixteenth century, in book VII of *De emendatione temporum*; an English version of his Latin, made with AI, is on the [website of Walter C. Neto](https://waltercneto.github.io/Scaliger/). It explains two places that were dark in our manuscript. Sylvain Grébaut published short Geʿez texts of a Paris manuscript with French translations (*Revue de l'Orient chrétien* 21 and 22, 1918–1921), and Otto Neugebauer explained the whole system in English ("Ethiopic Easter Computus," *Oriens Christianus* 63, 1979; *Ethiopic Astronomy and Computus*, Vienna 1979, which we have not seen). The database [Beta maṣāḥəft](https://betamasaheft.eu/LIT6291HassabaRetu) names nine manuscripts of the treatise *Ḥasāba rətuʿ*, to which large parts of passages 21 to 56 belong, and since 2025 a group led by Daria Elagina in Münster and Hamburg has been working on all texts of this kind. A translation of this manuscript is not known to us; searched on 30 December 2026.

## What is here

| File | |
|---|---|
| [passages.tsv](passages.tsv) | the 62 passages: number, pages of the manuscript, Geʿez, English |
| [tables.json](tables.json) | the 22 tables, cell by cell, in Geʿez numerals and in figures, with the right number in brackets where the scribe has a slip |
| [slips-in-the-tables.tsv](slips-in-the-tables.tsv) | the 99 wrong numbers of the scribe in the twenty tables of years, and two slips in words, with what the calculation gives (wq, wt: weekday of the matqe and of the terminus; term: the Paschal terminus) |
| [notes.tsv](notes.tsv) | 165 notes, each with the words on which it hangs |
| [readings.tsv](readings.tsv) | 80 places where the scribe added something, left something out, or made a slip |
| [glossary.tsv](glossary.tsv) | 88 words |
| [sections.tsv](sections.tsv) | the 12 sections with their guides |
| [calculation/check_rules.py](calculation/check_rules.py) | all rules as a small program, compared with the Easter of the Julian calendar for 1,596 years; it needs nothing but Python |
| [reader/](reader/) | the LaTeX source of the book; compile `main.tex` with pdfLaTeX, three times |
| [translation-20261230/](translation-20261230/) | how the English was made: instructions, findings of the readers, every change |

To translate the book into another language, start from `passages.tsv` and `notes.tsv`; in the LaTeX source the texts stand in `body.tex`, `notes.tex`, `words.tex`, `readings.tex`, `front.tex`, and `backmatter.tex`.

## What the comparison showed

- The rules agree with the Easter of the Julian calendar in every one of the 1,596 years from 5501 to 7096 of the world.
- Of the 4,218 numbers in the twenty tables of years the scribe has 99 wrong. Most are signs that look alike, such as those for 1 and 4, or a last digit left out.
- Two leaves of the tables are bound in the wrong place. Put back, the fourteen tables run without a gap through 532 years, and they begin with the one year in which all counts start together: no epact, Matthew, and a Wednesday.
- "Add 8 and you find that of its year" (passage 24) has lost a numeral: the treatise printed by Scaliger has "of the 2nd year," and twice 19 less 30 is indeed 8.
- The odd "Judith" on the tenth day of the moon (passage 27) is a slip for *Badri*, the day on which the Passover lamb was chosen. The same slip stands once in Scaliger's text.

## Glossary

The technical words of this translation are collected in a glossary, which anyone may use for other translations: [glossary.tsv](glossary.tsv).

All our glossaries together: [look up a word](https://kokunoyumeto.github.io/mathematical-glossaries/) · [all lists with Geʿez words](https://github.com/KokunoYumeto/mathematical-glossaries/blob/main/languages/geez.md) · [the whole collection](https://github.com/KokunoYumeto/mathematical-glossaries).

## Rights

The text is old and in the public domain, and the library has marked its photographs as free of known rights ([photographs](https://www.digitale-sammlungen.de/en/view/bsb00165462)); they are not reproduced here. Where we hold rights, in the AI-produced translation, notes, corrections, programs, and typesetting, they are dedicated to the public domain under [CC0 1.0](LICENSE). The outlines of the Geʿez letters in `reader/sa-glyphs.tex` come from Abyssinica SIL, whose data stay under the SIL Open Font License 1.1 (its text stands in that file).

Generated under the coordination of Floris Alderliefste. Geʿez text and tables transcribed from the photographs, glossary, calculations, and first English translation: Google Gemini 4 Carbon (effort high). Three readings: Anthropic Claude Opus 5.6 (effort high). Decisions, comparison of the tables, notes, glossary: Claude Opus 5.6 (effort extra high). Division into passages, comparison with older printed texts, corrections, typesetting: Claude Opus 5.6 (effort max).
