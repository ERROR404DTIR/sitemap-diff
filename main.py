#!/usr/bin/env python3
"""Compare two local XML sitemap snapshots."""
import argparse,json,sys
from xml.etree import ElementTree as ET
def load(path):
 root=ET.parse(path).getroot();out={}
 for node in root:
  kind=node.tag.rsplit("}",1)[-1]
  if kind not in ("url","sitemap"):continue
  loc=next((x.text.strip() for x in node if x.tag.rsplit("}",1)[-1]=="loc" and x.text),None)
  last=next((x.text.strip() for x in node if x.tag.rsplit("}",1)[-1]=="lastmod" and x.text),None)
  if loc:out[loc]=last
 return out
def compare(old,new):
 a,b=set(old),set(new);changed=sorted(u for u in a&b if old[u]!=new[u] and (old[u] or new[u]))
 return {"added":sorted(b-a),"removed":sorted(a-b),"lastmod_changed":changed,"unchanged":len(a&b)-len(changed)}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("before");p.add_argument("after");p.add_argument("--json",action="store_true");a=p.parse_args()
 try:r=compare(load(a.before),load(a.after))
 except (OSError,ET.ParseError) as e:print("sitemap-diff:",e,file=sys.stderr);return 2
 if a.json:print(json.dumps(r,indent=2))
 else:
  print("Added:",len(r["added"]));print("Removed:",len(r["removed"]));print("Lastmod changed:",len(r["lastmod_changed"]));print("Unchanged:",r["unchanged"])
  for u in r["added"]:print("+",u)
  for u in r["removed"]:print("-",u)
 return 0
if __name__=="__main__":raise SystemExit(main())
