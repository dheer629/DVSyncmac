import json,sys,glob
for f in sorted(glob.glob(sys.argv[1]+'/*/ui_results.json')):
    d=json.load(open(f)); n=f.split('/')[-2]
    print('==',n,sum(s['status']=='PASS' for s in d['steps']),'/',len(d['steps']), d.get('page_errors'))
    for s in d['steps']:
        if s['status']!='PASS':
            print(s['id'],s['title'][:70]); 
            for c in s['checks']:
                if not c['ok']: print('    x',c['name'][:110],'|',c.get('evidence','')[:330])
            if s.get('error'): print('    E',s['error'][:420])
