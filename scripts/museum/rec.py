"""python3 scripts/museum/rec.py <ids...>  - print the catalogue record text the notes must be written from."""
import json, sys
for i in sys.argv[1:]:
    r = json.load(open(f'data/museum/{i}.json'))
    print('=====', i, '|', r['title'], '|', r['tomb'])
    print('Culture:', '; '.join(c or '' for c in r['culture']), '| Date:', r['date'], '| Medium:', r['tech'], '| Size:', r['dim'], '| Credit:', r['credit'])
    if r['creators']: print('Maker:', ' / '.join((c.get('description') or '') for c in r['creators']))
    print('Description:', r['desc'])
    if r.get('dyk'): print('Note:', r['dyk'])
    if r['ins']: print('Inscriptions:', ' | '.join(r['ins'])[:700])
    if r['prov']: print('Provenance:', ' | '.join(r['prov'])[:900])
    if r['exh']: print('Exhibitions:', ' | '.join(r['exh'])[:220])
