"""Export only static files from a pinned commit; never deploy."""
import argparse, hashlib, io, json, subprocess, tarfile, zipfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--source',required=True);p.add_argument('--output',required=True);a=p.parse_args()
sha=subprocess.check_output(['git','rev-parse',a.source+'^{commit}'],text=True).strip()
out=Path(a.output);out.mkdir(parents=True,exist_ok=False);site=out/'site';site.mkdir()
archive=subprocess.check_output(['git','archive',sha])
with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
 for m in tar.getmembers():
  path=Path(m.name)
  if not m.isfile():continue
  if path.parts[0] not in {'ru','en','in','css','js','fonts','img'}:
   public={'index.html','404.html','style.css','favicon.png','CNAME','sitemap.xml','robots.txt','llms.txt'}
   if m.name not in public and not (len(path.parts)==1 and path.match('openai-business-profile-*.html')):continue
  dest=site/path;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(tar.extractfile(m).read())
files={str(f.relative_to(site)):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(site.rglob('*')) if f.is_file()}
manifest={'schema_version':1,'source_sha':sha,'publication':'NOT DEPLOYED','demo':'FICTIONAL; PAGE MEMORY ONLY','files_sha256':files}
(site/'PREVIEW_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
zpath=out/'blago-web2-preview.zip'
with zipfile.ZipFile(zpath,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for f in sorted(site.rglob('*')):
  if f.is_file():
   info=zipfile.ZipInfo(str(f.relative_to(site)),date_time=(2026,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;z.writestr(info,f.read_bytes())
checks={zpath.name:hashlib.sha256(zpath.read_bytes()).hexdigest(),'source_sha':sha}
(out/'SHA256SUMS.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(checks))
