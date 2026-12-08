#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 Artem Kuznetsov (Uexpert / Ю-эксперт)
"""Build a principle-only derived index from one canonical Markdown document."""
import argparse,json,os,re,sqlite3,tempfile
from pathlib import Path

def build(document,output):
 text=document.read_text()
 entries=re.findall(r'^### (V\d+)\. ([^\n]+)\n(.*?)(?=^### V\d+\.|\Z)',text,re.M|re.S)
 ids=[x[0] for x in entries]
 if not entries or len(ids)!=len(set(ids)):raise ValueError('Missing or duplicate V IDs')
 if output.resolve()==document.resolve():raise ValueError('Output cannot replace canonical document')
 output.parent.mkdir(parents=True,exist_ok=True)
 fd,name=tempfile.mkstemp(prefix=output.name+'.',dir=output.parent);os.close(fd);temp=Path(name)
 try:
  c=sqlite3.connect(temp)
  c.executescript('CREATE TABLE docs(id TEXT PRIMARY KEY,kind TEXT,source TEXT,page INTEGER,payload TEXT); CREATE TABLE sources(id TEXT PRIMARY KEY,payload TEXT); CREATE TABLE meta(key TEXT PRIMARY KEY,value TEXT); CREATE VIRTUAL TABLE search USING fts5(id UNINDEXED,body,tokenize="porter unicode61");')
  for ident,title,body in entries:
   candidate_line=re.search(r'\*\*Исходные ID:\*\*([^\n]+)',body)
   candidates=re.findall(r'[A-Z][A-Z-]*-N\d+|P\d+',candidate_line[1]) if candidate_line else []
   books=sorted({x.rsplit('-N',1)[0] for x in candidates if '-N' in x})
   payload={'id':ident,'title':title,'body':body.strip(),'candidate_ids':candidates,'book_ids':books}
   c.execute('INSERT INTO docs VALUES(?,?,?,?,?)',(ident,'principle','',None,json.dumps(payload,ensure_ascii=False)));c.execute('INSERT INTO search VALUES(?,?)',(ident,title+' '+body))
  meta={'version':'0.8.0-public','principles':len(entries),'pages':0,'sources':0,'single_active_principle_base':True,'source_text_distributed':False,'method':'SQLite FTS5 lexical retrieval','no_network_required':True}
  c.executemany('INSERT INTO meta VALUES(?,?)',[(k,json.dumps(v)) for k,v in meta.items()]);c.commit()
  if c.execute('PRAGMA integrity_check').fetchone()[0]!='ok':raise ValueError('Index failed integrity check')
  c.close();os.replace(temp,output)
 finally:
  if temp.exists():temp.unlink()
 return meta
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('document',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
 try:print(json.dumps(build(a.document.expanduser(),a.output.expanduser()),ensure_ascii=False))
 except (ValueError,OSError,sqlite3.Error) as e:p.exit(2,str(e)+'\n')
