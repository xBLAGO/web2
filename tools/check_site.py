"""Offline static checks: routes, local links, privacy surface and domain binding."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import importlib.util
import json
import subprocess
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
BASE='df8353742e39eb56e5be0527b10f1acace2f68ec'
class Page(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=[];self.scripts=[];self.csp=None;self.h1=0;self.lang=None;self.bad=[]
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if 'id' in d:self.ids.append(d['id'])
  if tag=='html':self.lang=d.get('lang')
  if tag=='h1':self.h1+=1
  if tag=='meta' and d.get('http-equiv','').lower()=='content-security-policy':self.csp=d.get('content')
  if tag=='script':self.scripts.append(d.get('src'));self.bad+=['inline script'] if 'src' not in d else []
  if tag in ('form','iframe','object','embed'):self.bad.append(tag)
  for k in ('href','src'):
   if k in d:self.links.append((tag,k,d[k]))
  if any(k.startswith('on') for k in d):self.bad.append('inline handler')
def main():
 files=[p for p in ROOT.rglob('*.html') if not any(x in ('node_modules','test-results','playwright-report','.git','docs','.preview') for x in p.relative_to(ROOT).parts)]
 parsed={}
 for path in files:
  p=Page();p.feed(path.read_text());parsed[path.resolve()]=p
  assert p.h1==1 and p.lang in ('ru','en','hi'),path
  assert len(p.ids)==len(set(p.ids)),path
  assert not p.bad,(path,p.bad)
  assert p.csp and "connect-src 'none'" in p.csp and "form-action 'none'" in p.csp and "script-src 'self'" in p.csp,path
  for src in p.scripts:assert not urlsplit(src).scheme and not src.startswith('//'),path
  for bad in ('mc.yandex','googletagmanager','webvisor','fonts.googleapis','user-scalable=no'):assert bad not in path.read_text(),(path,bad)
 for path,p in parsed.items():
  for tag,key,url in p.links:
   u=urlsplit(url)
   if u.scheme or u.netloc:continue
   assert not u.query,(path,url)
   target=path if not u.path else (path.parent/unquote(u.path)).resolve()
   if target.is_dir():target=target/'index.html'
   assert target.is_file(),(path,url,'missing file')
   if u.fragment:
    assert target in parsed and unquote(u.fragment) in parsed[target].ids,(path,url,'missing anchor')
 old=subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines()
 oldhtml=[p for p in old if p.endswith('.html')]
 assert all((ROOT/p).is_file() for p in oldhtml)
 assert (ROOT/'CNAME').read_bytes()==subprocess.check_output(['git','show',BASE+':CNAME'],cwd=ROOT)
 js=(ROOT/'js/demo.js').read_text()
 for bad in ('localStorage','sessionStorage','indexedDB','document.cookie','sendBeacon','XMLHttpRequest','WebSocket','fetch(','URLSearchParams','history.','location.'):assert bad not in js,bad
 for loc in ET.parse(ROOT/'sitemap.xml').getroot():
  url=next(iter(loc)).text;target=ROOT/urlsplit(url).path.strip('/')
  if target.is_dir():target=target/'index.html'
  assert target.is_file(),url
 report={'status':'PASS','base_sha':BASE,'pages':len(files),'old_html_routes_retained':len(oldhtml),'all_internal_links_and_anchors':'PASS','CNAME':'BYTE IDENTICAL','active_external_scripts':'NONE','storage_network_sinks_in_demo':'NONE','scope':'static assertions; browser checks separate'}
 print(json.dumps(report))
 return report
if __name__=='__main__':main()
