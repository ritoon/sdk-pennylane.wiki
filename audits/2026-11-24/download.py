from pathlib import Path
import subprocess,re,concurrent.futures,json,hashlib,time
root=Path(__file__).resolve().parent
(root/'pages').mkdir(exist_ok=True)
def fetch(url,dest):
 p=subprocess.run(['curl','--fail','--location','--silent','--show-error','--retry','2','--max-time','45','--user-agent','Mozilla/5.0',url,'-o',str(dest)],capture_output=True,text=True)
 return {'url':url,'file':str(dest.relative_to(root)),'ok':p.returncode==0,'error':p.stderr.strip(),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest() if p.returncode==0 else None}
r=fetch('https://pennylane.readme.io/llms.txt',root/'index.txt')
assert r['ok'],r
urls=list(dict.fromkeys(re.findall(r'https://pennylane\.readme\.io/reference/[\w.-]+\.md',(root/'index.txt').read_text())))
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
 results=list(pool.map(lambda url:fetch(url,root/'pages'/url.rsplit('/',1)[1]),urls))
(root/'downloads.json').write_text(json.dumps([r]+results,indent=2))
print(json.dumps({'pages':len(results),'success':sum(x['ok'] for x in results),'failed':[x for x in results if not x['ok']]},indent=2))
