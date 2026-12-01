#!/usr/bin/env python3
"""Validate the public subset; not a proof of literary or causal correctness."""
import csv,hashlib,json,re,sys
from pathlib import Path
from collections import Counter
R=Path(__file__).resolve().parents[1]
def validate(root=R):
 errors=[]
 def check(ok,msg):
  if not ok:errors.append(msg)
 paths=sorted((root/'world-database').glob('W*.json'))
 data={p.stem:json.loads(p.read_text(encoding='utf-8')) for p in paths}
 rows=[x for v in data.values() for x in v];ids=Counter(x.get('id') for x in rows)
 check(all(k and v==1 for k,v in ids.items()),'duplicate or missing ID')
 m=json.loads((root/'PUBLIC_STATUS.json').read_text())
 check(m['dataset_counts']=={k:len(v) for k,v in data.items()},'dataset count mismatch')
 check(m['total']==len(rows),'total count mismatch')
 for name in ('author-only','archive','outline','world-database/W20-secrets.json'):
  check(not (root/name).exists(),'private path: '+name)
 for x in rows:
  check(x.get('status') in {'APPROVED','BASELINE','DRAFT','PROPOSED','RETIRED'} and bool(x.get('source')),'invalid status/source '+str(x.get('id')))
  for k,v in x.items():
   check(k not in {'truth','secret_ref','payoff','author_truth'},'private field '+k)
   if k.endswith('_ref') and isinstance(v,str) and v:check(v in ids,'dangling ref '+x['id']+' '+k)
  for ref in x.get('assets',[]):check(ref in ids,'missing asset '+str(ref))
  for k in ('participants','observers'):
   if k in x:
    for ref in x[k].split(','):check(ref in ids,'missing participant '+ref)
 realms=data.get('W01-realms',[]);check([x['rank'] for x in realms]==list(range(1,26)),'realm ranks')
 g=Counter(x['group'] for x in data.get('W02-dao',[]));check(len(g)==12 and set(g.values())=={9},'dao counts')
 check(len(data.get('W12-races',[]))==24,'race counts')
 for x in data.get('W25-opportunities',[]):
  for k in ('effect','condition','cost','limit','counter','holder','dao_ref'):check(bool(x.get(k)),'opportunity missing '+k)
 for rid in range(25,31):check(any(x.get('id')==f'RULE-{rid:03}' and x.get('status')=='APPROVED' for x in data.get('W22-rules',[])),'missing approved opportunity rule')
 with (root/'ledgers/chapter_index.csv').open(encoding='utf-8-sig') as f:chaps=list(csv.DictReader(f))
 check(len(chaps)==m['draft_chapters']==3,'chapter count')
 for c in chaps:
  check(c['status']=='DRAFT','unapproved canon chapter')
  for k in ('full_text','summary'):
   p=root/c[k];check(p.is_file(),'missing '+k)
  p=root/c['full_text']
  if p.is_file():check(hashlib.sha256(p.read_bytes()).hexdigest()==c['sha256'],'draft hash mismatch')
 check({p.stem for p in (root/'chapters/drafts').glob('CH*.md')}=={'CH0001','CH0002','CH0003'},'unexpected chapter')
 return errors,len(rows)
if __name__=='__main__':
 e,n=validate();print('\n'.join('FAIL '+x for x in e) if e else f'PASS: {n} public records, draft integrity, references, selected rule checks');sys.exit(bool(e))
