"""Add words + phrases from a JSON spec to a <lang>Words.ts (skips existing keys).
Usage: python art/lessons/add_words.py spec.json [src/data/<lang>Words.ts] [PREFIX e.g. HAUSA]"""
import re, sys, json
p=sys.argv[2] if len(sys.argv)>2 else 'src/data/hausaWords.ts'; W=sys.argv[3] if len(sys.argv)>3 else 'HAUSA'
s=open(p,encoding='utf-8').read()
spec=json.load(open(sys.argv[1],encoding='utf-8'))
a=s.index(W+'_WORDS'); b=s.index(W+'_PHRASES: Record')
have=set(x or y for x,y in re.findall(r"^  (?:'([^']+)'|\"([^\"]+)\"):",s[a:b],re.M))
c=s.index(W+'_PHRASES: Record'); d=s.index('\n}\n',c)
haveP=set(x or y for x,y in re.findall(r"^  (?:'([^']+)'|\"([^\"]+)\"):",s[c:d],re.M))
def q(t): return '"'+t+'"' if "'" in t else "'"+t+"'"
added=[]
for k,en,fr,say in spec['words']:
    if k in have: continue
    have.add(k); added.append(f"  {(q(k)+':').ljust(13)} {{ mean: {q(en)}, meanFr: {q(fr)}, say: {q(say)} }},")
end=s.index('\n}\n',a)+1
s=s[:end]+f"  // ── {spec['tag']}. NEEDS native review. ──\n"+"\n".join(added)+"\n"+s[end:]
c=s.index(W+'_PHRASES: Record'); d=s.index('\n}\n',c)+1
ph=[]
for k,en,fr,lit,litfr in spec.get('phrases',[]):
    if k in haveP: continue
    haveP.add(k)
    extra=f", lit: {q(lit)}, litFr: {q(litfr)}" if lit else ''
    ph.append(f"  {(q(k)+':').ljust(20)} {{ mean: {q(en)}, meanFr: {q(fr)}{extra} }},")
s=s[:d]+f"  // {spec['tag']}, NEEDS native review\n"+"\n".join(ph)+"\n"+s[d:]
open(p,'w',encoding='utf-8').write(s)
print(len(added),'words',len(ph),'phrases')
