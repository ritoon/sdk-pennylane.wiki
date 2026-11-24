import os
import json,re,copy,hashlib
from pathlib import Path
root=Path(__file__).resolve().parent
local=json.loads((Path(os.environ['SDK_REPO'])/'internal/spec/company.json').read_text())
ignore={'description','summary','example','examples','title','externalDocs','tags'}
def resolve(v,doc,stack=()):
 if isinstance(v,list): return [resolve(x,doc,stack) for x in v]
 if not isinstance(v,dict):return v
 if '$ref' in v:
  ref=v['$ref'];assert ref.startswith('#/'),ref
  assert ref not in stack,('cycle',ref)
  target=doc
  for part in ref[2:].split('/'): target=target[part.replace('~1','/').replace('~0','~')]
  return resolve(target,doc,stack+(ref,))
 return {k:resolve(x,doc,stack) for k,x in v.items()}
def normalize(v):
 if isinstance(v,list):return [normalize(x) for x in v]
 if not isinstance(v,dict):return v
 v={k:normalize(x) for k,x in v.items()}
 parts=v.get('allOf',[])
 if parts and (len(parts)==1 or parts[0].get('type')=='string') and not(len(parts)==2 and 'pattern' in parts[0] and 'pattern' in parts[1]):
  for part in parts:
   for k,x in part.items():v.setdefault(k,x)
  del v['allOf']
 return v
def semantic(v,key=''):
 if isinstance(v,list):
  a=[semantic(x) for x in v]
  return sorted(a,key=lambda x:json.dumps(x,sort_keys=True)) if key in {'required','enum','security','parameters'} else a
 if not isinstance(v,dict):return v
 return {k:semantic(x,k) for k,x in v.items() if k not in ignore and not k.startswith('x-')}
def diffs(a,b,path=''):
 out=[]
 if type(a)!=type(b):return [{'path':path,'sdk':a,'official':b}]
 if isinstance(a,dict):
  for k in sorted(a.keys()|b.keys()):
   sub=path+'/'+k.replace('~','~0').replace('/','~1')
   if k not in a:out.append({'path':sub,'sdk':'<ABSENT>','official':b[k]})
   elif k not in b:out.append({'path':sub,'sdk':a[k],'official':'<ABSENT>'})
   else:out+=diffs(a[k],b[k],sub)
 elif isinstance(a,list):
  if len(a)!=len(b):out.append({'path':path,'sdk':a,'official':b})
  else:
   for i,(x,y) in enumerate(zip(a,b)):out+=diffs(x,y,path+'/'+str(i))
 elif a!=b:out.append({'path':path,'sdk':a,'official':b})
 return out
if __name__ == '__main__':
 rows=[]
 for f in sorted((root/'pages').glob('*.md')):
  text=f.read_text()
  match=re.search(r'# OpenAPI definition\s*`{3,}json\s*(.*?)\n`{3,}',text,re.S)
  if not match:continue
  doc=json.loads(match[1])
  for path,methods in doc['paths'].items():
   for method,op in methods.items():
    assert 'operationId' in op,(path,method)
    existing=local['paths'].get(path,{}).get(method)
    row={'operationId':op['operationId'],'file':f.name,'method':method,'path':path,'official_updated_at':re.search(r'updatedAt: (.*)',text).group(1) if 'updatedAt:' in text else None}
    if existing is None:row['missing']=True;row['diffs']=[]
    else:
     a=normalize(resolve(existing,local));b=normalize(resolve(op,doc))
     row['diffs']=diffs(semantic(a),semantic(b))
     a.pop('externalDocs',None); b.pop('externalDocs',None)
     row['text_diffs']=diffs(a,b)
     row['server_diffs']=diffs(local.get('servers'),doc.get('servers'))
    rows.append(row)
 (root/'comparison.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 print('Operations',len(rows),'identiques structurellement',sum(not r['diffs'] and not r.get('missing') for r in rows))
 for r in rows:
  if r['diffs'] or r.get('missing'):
   print(r['operationId'],len(r['diffs']),'écarts')
   for d in r['diffs'][:8]:print(' ',d['path'],str(d['sdk'])[:120],'=>',str(d['official'])[:120])
 print('Descriptions/métadonnées modifiées:',sum(bool(r.get('text_diffs')) for r in rows))
