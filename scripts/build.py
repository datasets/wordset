"""Builds words, meanings and parts-of-speech CSVs from the Wordset dictionary JSON.
python3 scripts/build.py <path to a clone of github.com/wordset/wordset-dictionary>

Contributor and editor usernames are left out.
"""
import collections, csv, glob, json, os, sys

src = sys.argv[1]
words, meanings = [], []
for path in sorted(glob.glob(os.path.join(src, 'data', '*.json'))):
    for key, e in json.load(open(path, encoding='utf-8')).items():
        ms = e.get('meanings', [])
        words.append({'word': e['word'], 'wordset_id': e['wordset_id'], 'meanings': len(ms),
                      'labels': '; '.join(l['name'] if isinstance(l, dict) else str(l) for l in e.get('labels', []))})
        for i, m in enumerate(ms, 1):
            meanings.append({'meaning_id': m['id'], 'word': e['word'], 'meaning_order': i,
                             'part_of_speech': m['speech_part'], 'definition': m['def'].strip(),
                             'example': (m.get('example') or m.get('-example') or '').strip(),  # one source entry has a malformed '-example' key
                             'synonyms': '; '.join(s for s in m.get('synonyms', []) if s),
                             'labels': '; '.join(l['name'] if isinstance(l, dict) else str(l) for l in m.get('labels', []))})
words.sort(key=lambda w: (w['word'].lower(), w['word']))
meanings.sort(key=lambda m: (m['word'].lower(), m['word'], m['meaning_order']))
# Spelling variants (aesthetic, esthetic) share a wordset_id and meaning ids, so key by word.
assert len({w['word'] for w in words}) == len(words)
assert len({(m['word'], m['meaning_order']) for m in meanings}) == len(meanings)


def write(path, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader(); w.writerows(rows)


write('data/words.csv', words)
write('data/meanings.csv', meanings)
pos = collections.Counter(m['part_of_speech'] for m in meanings)
write('data/parts-of-speech.csv', [{'part_of_speech': p, 'meanings': n, 'percent': round(100 * n / len(meanings), 1)}
                                   for p, n in pos.most_common()])
print(len(words), len(meanings), pos.most_common(4))
