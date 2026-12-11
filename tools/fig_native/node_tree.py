import json,collections
m=json.load(open('message.json'));nc=m['nodeChanges']
def key(n): return (n['guid']['sessionID'],n['guid']['localID'])
byid={key(n):n for n in nc}; kids=collections.defaultdict(list)
for n in nc:
    p=n.get('parentIndex')
    if p: kids[(p['guid']['sessionID'],p['guid']['localID'])].append(n)
for v in kids.values(): v.sort(key=lambda n:n['parentIndex']['position'])
def walk(n,d=0):
    yield n,d
    for c in kids[key(n)]: yield from walk(c,d+1)
def find(name,typ=None): return [n for n in nc if n.get('name')==name and (typ is None or n['type']==typ)]
def chars(n): return (n.get('textData') or {}).get('characters')
