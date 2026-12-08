#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 Artem Kuznetsov (Uexpert / Ю-эксперт)
"""One local principle base plus primary-source page retrieval. No network calls."""
import argparse
from collections import Counter
from datetime import datetime,timezone
import json,os,re,sqlite3,sys
from pathlib import Path
DEFAULT_DB=Path(__file__).resolve().parents[1]/'assets/knowledge.sqlite'
ALIASES={'таблиц':'table','карт':'map','цвет':'color','шкал':'scale','пропуск':'missing','неопредел':'uncertainty','интервал':'interval','лекци':'presentation','слайд':'slide','сравнен':'comparison','причин':'causal','классификац':'classification','панел':'panel','аудитор':'audience','подпис':'label','шрифт':'font'}
STOP={'a','the','is','of','to','and','for','in','on','with','what','how','и','в','на','для','по','как','что','из','или','это','нужно','нужна'}
def prefix_terms(tokens):
 # Transparent approximate suffix removal for lexical search, not full morphology.
 suffixes=sorted(['иями','ями','ами','иях','ого','ему','ыми','ими','ов','ев','ах','ях','ая','яя','ое','ее','ые','ие','ый','ий','ой','ых','их','ую','юю','ом','ем','ам','ям','а','я','ы','и','у','ю','е','о','ь'],key=len,reverse=True)
 out=[]
 for token in tokens:
  if re.fullmatch('[а-яё]+',token) and len(token)>=5:
   root=token
   for suffix in suffixes:
    if token.endswith(suffix) and len(token)-len(suffix)>=3:
     root=token[:-len(suffix)];break
   out.append('"'+root+'"*')
  else:out.append('"'+token+'"')
 return list(dict.fromkeys(out))
def emit(v):print(json.dumps(v,ensure_ascii=False,indent=2))
def load_pack(config):
 path=Path(config).expanduser().resolve()
 obj=json.loads(path.read_text())
 if obj.get('schema_version')!=1:raise ValueError('Unsupported personal-pack schema_version')
 def resolve(value):return (path.parent/Path(value).expanduser()).resolve()
 for field in ('principles','database'):
  if not isinstance(obj.get(field),str):raise ValueError('Personal pack needs '+field)
 pack={'config':path,'principles':resolve(obj['principles']),'database':resolve(obj['database']),'styles':[]}
 for style in obj.get('styles',[]):
  if not isinstance(style,dict) or not isinstance(style.get('id'),str) or not isinstance(style.get('reference'),str):raise ValueError('Style needs id and reference')
  pack['styles'].append({'id':style['id'],'reference':resolve(style['reference'])})
 if len({x['id'] for x in pack['styles']})!=len(pack['styles']):raise ValueError('Duplicate style ID')
 if obj.get('books_manifest'):pack['books_manifest']=resolve(obj['books_manifest'])
 pack['default_style']=obj.get('default_style')
 if pack['default_style'] is not None and pack['default_style'] not in {x['id'] for x in pack['styles']}:raise ValueError('default_style must name a configured style')
 return pack

def check_pack(pack):
 for key in ('principles','database','books_manifest'):
  if key in pack and not pack[key].is_file():raise ValueError('Missing pack file: '+str(pack[key]))
 for style in pack['styles']:
  if not style['reference'].is_file():raise ValueError('Missing style reference: '+str(style['reference']))
 ids=re.findall(r'^### (V\d+)\.',pack['principles'].read_text(),re.M)
 if not ids or len(ids)!=len(set(ids)):raise ValueError('Canonical Markdown has missing or duplicate V IDs')
 con=sqlite3.connect(pack['database'].as_uri()+'?mode=ro',uri=True)
 try:
  if con.execute('PRAGMA integrity_check').fetchone()[0]!='ok':raise ValueError('Invalid database')
  indexed={row[0] for row in con.execute("SELECT id FROM docs WHERE kind='principle'")}
  if indexed!=set(ids):raise ValueError('Markdown/database principle IDs differ; rebuild the index')
 finally:con.close()
 return {'status':'passed','principles':len(ids),'styles':[x['id'] for x in pack['styles']], 'default_style':pack['default_style'], 'canonical_document':str(pack['principles']),'database':str(pack['database']),'note':'Checks files and ID consistency, not semantic accuracy or rights to share books.'}

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--db',type=Path,default=None);p.add_argument('--config',type=Path,default=None);sub=p.add_subparsers(dest='command',required=True)
 q=sub.add_parser('search');q.add_argument('query');q.add_argument('--kind',choices=['all','principle','page'],default='all');q.add_argument('--source');q.add_argument('--limit',type=int,default=3)
 g=sub.add_parser('get');g.add_argument('id');sub.add_parser('status');sub.add_parser('config-check');a=p.parse_args()
 config=a.config or os.environ.get('VISUAL_COMMUNICATION_CONFIG')
 pack=load_pack(config) if config else None
 if a.command=='config-check':
  if not pack:raise ValueError('Set --config or VISUAL_COMMUNICATION_CONFIG to a personal-pack JSON file')
  emit(check_pack(pack));return
 if pack:check_pack(pack)
 a.db=(a.db.expanduser().resolve() if a.db else pack['database'] if pack else DEFAULT_DB)
 if not a.db.is_file():raise ValueError('Local knowledge index missing. Read references/unified-principles.md; NotebookLM is optional.')
 c=sqlite3.connect(a.db.resolve().as_uri()+'?mode=ro&immutable=1',uri=True);c.row_factory=sqlite3.Row
 meta={x['key']:json.loads(x['value']) for x in c.execute('SELECT * FROM meta')}
 if a.command=='status':emit({'summary':meta,'sources':[json.loads(x[0]) for x in c.execute('SELECT payload FROM sources')]});return
 if a.command=='get':
  x=c.execute('SELECT * FROM docs WHERE id=?',(a.id,)).fetchone()
  if not x:raise ValueError('Unknown ID; old P/N IDs are provenance, not separate active principles')
  data=json.loads(x['payload'])
  if x['source']:
   source=json.loads(c.execute('SELECT payload FROM sources WHERE id=?',(x['source'],)).fetchone()[0]);data['source']=source;data['original_available']=Path(source['local_path']).is_file()
  emit(data);return
 if not 1<=a.limit<=10:raise ValueError('limit must be1..10')
 if a.source and not c.execute('SELECT 1 FROM sources WHERE id=?',(a.source,)).fetchone():raise ValueError('Unknown source ID')
 raw=[t for t in re.findall(r'[^\W_]+',a.query.lower()) if t not in STOP][:20]
 if not raw:raise ValueError('Provide a substantive search term')
 # Search Russian originals and English glossary equivalents; no claim of semantic search.
 tokens=list(dict.fromkeys(raw));english=list(dict.fromkeys(next((v for k,v in ALIASES.items() if t.startswith(k)),t) for t in tokens))
 groups={};modes={}
 for kind in (['principle','page'] if a.kind=='all' else [a.kind]):
  rows=[]
  plans=[('original_all',['"'+t+'"' for t in tokens],' AND ')]
  if english!=tokens:plans.append(('translated_all',['"'+t+'"' for t in english],' AND '))
  if any(re.search('[а-яё]',t) for t in tokens):
   prefixes=prefix_terms(tokens);plans.append(('russian_prefix_all',prefixes,' AND '))
   plans.append(('prefix_any_fallback',list(dict.fromkeys(prefixes+['"'+t+'"' for t in english])),' OR '))
  else:plans.append(('any_term_fallback',['"'+t+'"' for t in tokens],' OR '))
  for mode,clauses,op in plans:
   query=op.join(clauses);filt='';params=[query,kind]
   if a.source:
    if kind=='page':filt=' AND d.source=?'
    else:filt=" AND EXISTS(SELECT 1 FROM json_each(d.payload,'$.book_ids') b WHERE b.value=?)"
    params.append(a.source)
   params.append(a.limit)
   rows=c.execute("SELECT d.*,snippet(search,1,'[',']',' … ',65) excerpt,bm25(search) rank FROM search JOIN docs d ON search.id=d.id WHERE search MATCH ? AND d.kind=?"+filt+' ORDER BY rank LIMIT ?',params).fetchall()
   if rows:break
  modes[kind]=mode;result=[]
  for x in rows:
   item={'id':x['id'],'excerpt':x['excerpt'],'rank':x['rank']}
   if kind=='principle':item['principle']=json.loads(x['payload'])
   else:
    source=json.loads(c.execute('SELECT payload FROM sources WHERE id=?',(x['source'],)).fetchone()[0]);rec=json.loads(x['payload']);item.update(source_id=x['source'],title=source['title'],pdf_page=x['page'],printed_page=None,extraction=rec.get('extraction'),ocr_verified=rec.get('ocr_verified'),source_sha256=source['sha256'],original_path=source['local_path'],original_available=Path(source['local_path']).is_file(),coverage=source['coverage'],text_extraction_only=True)
   result.append(item)
  groups[kind]=result
 emit({'query':a.query,'terms':tokens,'english_terms':english,'prefix_terms':prefix_terms(tokens),'match_mode':modes,'results':groups,'note':'Public package: principles only; book pages are not distributed. No hit is not absence. Check conditions, provenance and original figures.'})
if __name__=='__main__':
 try:main()
 except (ValueError,sqlite3.Error,OSError) as exc:print(json.dumps({'error':str(exc)},ensure_ascii=False),file=sys.stderr);sys.exit(2)
