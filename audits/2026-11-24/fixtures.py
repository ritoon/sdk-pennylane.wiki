import json,re
from pathlib import Path
from compare import resolve,normalize
root=Path(__file__).resolve().parent
def merge(a,b):
 if isinstance(a,dict) and isinstance(b,dict):
  a=dict(a)
  for k,v in b.items():a[k]=merge(a[k],v) if k in a else v
  return a
 return b

def example(s):
 if 'enum' in s:return next((x for x in s['enum'] if x is not None),None)
 if 'oneOf' in s or 'anyOf' in s:
  parts=s.get('oneOf',s.get('anyOf'));chosen=next((x for x in parts if x.get('enum')!=[None]),parts[0]);s=merge({k:v for k,v in s.items() if k not in {'oneOf','anyOf'}},chosen)
 if 'allOf' in s:
  merged={k:v for k,v in s.items() if k!='allOf'}
  for part in s['allOf']:merged=merge(merged,part)
  s=merged
 typ=s.get('type')
 if typ=='object' or 'properties' in s:
  obj={k:example(v) for k,v in s.get('properties',{}).items()}
  if isinstance(s.get('additionalProperties'),dict):obj['audit']=example(s['additionalProperties'])
  return obj
 if typ=='array':return [example(s.get('items',{}))]
 if typ=='boolean':return True
 if typ in {'integer','number'}:return 1
 if typ=='string':
  fmt=s.get('format');formats={'date':'2026-11-24','date-time':'2026-11-24T10:00:00Z','uuid':'123e4567-e89b-12d3-a456-426614174000','email':'audit@example.org','uri':'https://example.org/audit'}
  if fmt in formats:return formats[fmt]
  if s.get('example') is not None and isinstance(s['example'],str):return s['example']
  return '1' if 'pattern' in s else 'audit'
 return None
fixtures=[]
for f in sorted((root/'pages').glob('*.md')):
 m=re.search(r'# OpenAPI definition\s*`{3,}json\s*(.*?)\n`{3,}',f.read_text(),re.S)
 if not m:continue
 doc=json.loads(m[1])
 for path,ms in doc['paths'].items():
  for verb,op in ms.items():
   op=normalize(resolve(op,doc));req=op.get('requestBody',{}).get('content',{});media=next(iter(req),None)
   entry={'operationId':op['operationId'],'requestMedia':media,'request':example(req[media]['schema']) if media else None,'responses':[]}
   for status,r in op['responses'].items():
    if status.startswith('2') and 'application/json' in r.get('content',{}):entry['responses'].append({'status':int(status),'payload':example(r['content']['application/json']['schema'])})
   fixtures.append(entry)
(root/'fixtures.json').write_text(json.dumps(fixtures,ensure_ascii=False,indent=2))
print('fixtures',len(fixtures))
