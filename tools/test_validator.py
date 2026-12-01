import unittest,tempfile,shutil,json
from pathlib import Path
from canon_validator import validate,R
class TestPublic(unittest.TestCase):
 def test_baseline(self): self.assertEqual(validate()[0],[])
 def mutate(self,file,fn,expected):
  with tempfile.TemporaryDirectory() as d:
   r=Path(d)/'repo';shutil.copytree(R,r,ignore=shutil.ignore_patterns('.git','__pycache__'));p=r/'world-database'/file;v=json.loads(p.read_text());fn(v);p.write_text(json.dumps(v));self.assertTrue(any(expected in e for e in validate(r)[0]))
 def test_duplicate(self): self.mutate('W01-realms.json',lambda x:x[1].update(id=x[0]['id']),'duplicate')
 def test_reference(self): self.mutate('W02-dao.json',lambda x:x[0].update(interaction_ref='MISSING'),'dangling ref')
 def test_secret(self): self.mutate('W25-opportunities.json',lambda x:x[0].update(truth='private'),'private field')
 def test_cost(self): self.mutate('W25-opportunities.json',lambda x:x[0].update(cost=''),'opportunity missing cost')
 def test_count(self): self.mutate('W25-opportunities.json',lambda x:x.pop(),'count mismatch')
 def test_hash(self):
  with tempfile.TemporaryDirectory() as d:
   r=Path(d)/'repo';shutil.copytree(R,r,ignore=shutil.ignore_patterns('.git','__pycache__'));p=r/'chapters/drafts/CH0001.md';p.write_text(p.read_text()+'X');self.assertTrue(any('draft hash mismatch' in e for e in validate(r)[0]))
if __name__=='__main__':unittest.main()
