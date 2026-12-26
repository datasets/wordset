Which English word has the most meanings? In Wordset, an open dictionary, it is "cut", with 70. This dataset has the whole dictionary as tables: 108,000 words and phrases with 163,000 definitions, each with its part of speech, and example sentences and synonyms where given. Wordset was built from Princeton's WordNet and edited by volunteers on wordset.org from 2015 to 2017; this is its final release.

## What stands out

- **Short, everyday words have the most meanings**: cut (70), break (61), run (57), play (52), make (51) and light (46).
- **Most words have just one meaning**: 78% of the 108,000 entries.
- **Nearly two thirds of meanings are nouns** (63%), then adjectives (18%), verbs (15%) and adverbs (3%).

## Data

- `data/meanings.csv`: one row per meaning (163,274), with the word, part of speech, definition, example sentence (for 23%) and synonyms (for 61%).
- `data/words.csv`: one row per word or phrase (108,133), with its number of meanings.
- `data/parts-of-speech.csv`: meanings by part of speech.

## Caveats

- **Spelling variants are separate entries with the same meanings** ("aesthetic", "esthetic"); they share a `wordset_id`.
- **Not a complete or current dictionary.** It reflects WordNet's coverage plus volunteer edits up to 2017; many recent words and senses are missing, and grammatical words (articles, prepositions) are barely covered.
- **Meaning counts depend on how finely a dictionary splits senses**; another dictionary would give different numbers.
- Five entries have no meanings in the source; they are kept in `words.csv` with 0.
- Contributor and editor usernames in the source are left out.

## Source and licence

[Wordset dictionary](https://github.com/wordset/wordset-dictionary), final release, `data/*.json` at commit `4503bfa` (14 March 2025), retrieved 12 December 2026.

Licence: [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/): "Wordset by Wordset, Inc. is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License." If you share an adapted version, it must carry the same licence. Wordset includes WordNet 3.0, whose notice must appear with copies:

> WordNet Release 3.0 This software and database is being provided to you, the LICENSEE, by Princeton University under the following license. By obtaining, using and/or copying this software and database, you agree that you have read, understood, and will comply with these terms and conditions.: Permission to use, copy, modify and distribute this software and database and its documentation for any purpose and without fee or royalty is hereby granted, provided that you agree to comply with the following copyright notice and statements, including the disclaimer, and that the same appear on ALL copies of the software, database and documentation, including modifications that you make for internal use or for distribution. WordNet 3.0 Copyright 2006 by Princeton University. All rights reserved. THIS SOFTWARE AND DATABASE IS PROVIDED "AS IS" AND PRINCETON UNIVERSITY MAKES NO REPRESENTATIONS OR WARRANTIES, EXPRESS OR IMPLIED. BY WAY OF EXAMPLE, BUT NOT LIMITATION, PRINCETON UNIVERSITY MAKES NO REPRESENTATIONS OR WARRANTIES OF MERCHANT- ABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE OR THAT THE USE OF THE LICENSED SOFTWARE, DATABASE OR DOCUMENTATION WILL NOT INFRINGE ANY THIRD PARTY PATENTS, COPYRIGHTS, TRADEMARKS OR OTHER RIGHTS. The name of Princeton University or Princeton may not be used in advertising or publicity pertaining to distribution of the software and/or database. Title to copyright in this software, database and any associated documentation shall at all times remain with Princeton University and LICENSEE agrees to preserve same.

Changes made here: JSON converted to CSV tables; synonyms and label names joined into text fields (the labels' dialect flags and parent labels are left out); surrounding whitespace trimmed from definitions and examples (six headwords, such as "kumiss ", keep the trailing space they have in the source) and empty synonym slots dropped; one example stored under a malformed key ("tears of joy") recovered; usernames left out.

## Upkeep

Frozen snapshot of Wordset's final release (the project closed in 2017), retrieved 12 December 2026. `scripts/build.py` rebuilds the tables from a clone of the source repository.
