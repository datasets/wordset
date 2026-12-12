# Fact check: wordset

```sh
cat data/parts-of-speech.csv
python3 -c "import csv;W=list(csv.DictReader(open(\"data/words.csv\")));print(len(W),sorted(((int(w[\"meanings\"]),w[\"word\"]) for w in W),reverse=True)[:6],sum(w[\"meanings\"]==\"1\" for w in W)/len(W))"
```
Cross-check: count meanings for "cut" in data/c.json of the source repo.
