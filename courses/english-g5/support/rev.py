import json,re,sys
d=json.load(open(sys.argv[1])); full='-f' in sys.argv
c=lambda s: re.sub(r'\[\[([^|\]]*)\|[^\]]*\]\]',r'\1',str(s))
for x in d['units']:
  for L in x['unit']['lessons']:
    print('==',L['id'])
    for e in L['exercises']:
      if e['id']=='kw': print(' KW', ', '.join(r[0]+'='+c(r[1]) for r in e['table'])); continue
      if e['type'] in('tell','show'):
        if full and e['type']=='tell' and e.get('kind') in (None,'rule'): print(' T',e['id'],c(e.get('text','')))
        continue
      print(' [%s]%s %s | %s'%(e['id'],'G' if e.get('guided') else '',e['type'][:6],c(e.get('instruction',''))[:200]))
      if full and e.get('bridge'): print('     B:',c(e['bridge'])[:260])
