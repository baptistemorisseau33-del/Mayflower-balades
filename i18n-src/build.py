import json,sys,glob,os
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.path.insert(0,os.path.join(D,'x'))
from ui import UI,MODES,INTRO
from loops import LOOPS
import ui_new as N
from loops_new import LOOPS_NEW
KEYS=json.load(open(os.path.join(D,'x','stop_keys.json')))
def tsv(name):
    return [l.rstrip('\n').split('|') for l in open(os.path.join(D,'x',name),encoding='utf-8') if l.strip()]
# --- UI: formal zh (您), motor scooter wording, ru formal fixes, es/de
def zhf(v): return v.replace('你', '您').replace('滑板车', '踏板摩托车')
UI['zh']={k:(v if k=='exText' else zhf(v)) for k,v in UI['zh'].items()}; UI['zh'].update(N.ZH_EXTRA)
MODES['zh']={m:{k:zhf(v) for k,v in d.items()} for m,d in MODES['zh'].items()}
UI['ru'].update(N.RU_FIX)
for m,d in N.MODES_RU_FIX.items(): MODES['ru'][m].update(d)
UI['ar'].update(N.AR_EXTRA)
UI['es']=N.ES; UI['de']=N.DE; MODES['es']=N.MODES_ES; MODES['de']=N.MODES_DE
INTRO['es']=INTRO['en'] if 'en' in INTRO else {}; INTRO['de']=INTRO['es']
for k,v in LOOPS_NEW.items():
    LOOPS.setdefault(k,{}).update(v)
for k in LOOPS:
    if 'zh' in LOOPS[k]: LOOPS[k]['zh']=[zhf(x) for x in LOOPS[k]['zh']]
out={}
for L in ['zh','ar','ru','es','de']:
    stops={}
    for f in sorted(glob.glob(os.path.join(D,'stories',L+'_*.json'))):
        stops.update(json.load(open(f)))
    for f in sorted(glob.glob(os.path.join(D,'stories','long_'+L+'_*.json'))):
        for k,v in json.load(open(f)).items():
            if k in stops: stops[k]=stops[k][:5]+[v]
    if L in ('es','de'):
        for r in tsv('stops_'+L+'.txt'): stops[KEYS[int(r[0])]]=[r[1],r[2],'','','']
    else:
        j={'zh':1,'ar':3,'ru':5}[L]
        for r in tsv('stops_zar.txt'):
            k=KEYS[int(r[0])]
            if k not in stops: stops[k]=[r[j],r[j+1],'','','']
    if L=='zh': stops={k:[zhf(v[0]),zhf(v[1])]+v[2:] for k,v in stops.items()}
    out[L]={'ui':UI[L],'modes':MODES[L],'intro':INTRO.get(L,{}),'loops':{k:v[L] for k,v in LOOPS.items() if L in v},'stops':stops}
    print(L,len(stops),'stops',len(out[L]['loops']),'loops',len(out[L]['ui']),'ui')
js=open(os.path.join(D,'apply.js')).read()+'\nwindow.MF_I18N = '+json.dumps(out,ensure_ascii=False)+';\n'
open(os.path.join(D,'..','i18n.js'),'w').write(js)
