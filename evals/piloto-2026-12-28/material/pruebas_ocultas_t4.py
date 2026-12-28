import copy,json,subprocess,sys,tempfile,pathlib
W=pathlib.Path(sys.argv[1]).resolve(); base=json.loads((pathlib.Path(__file__).resolve().parents[2]/'examples/synthetic-pair.json').read_text())
def rec(pair='p1',task='a',syn=False,**pl):
    d=copy.deepcopy(base); d.update(synthetic=syn,pair_id=pair,task_id=task); d['runs']['plugin'].update(pl); return d
def run(files,*args,missing=False):
    with tempfile.TemporaryDirectory() as t:
        d=pathlib.Path(t)/'d'
        if not missing:
            d.mkdir()
            for n,c in files.items():
                p=d/n; p.parent.mkdir(exist_ok=True)
                p.write_bytes(c) if isinstance(c,bytes) else p.write_text(c if isinstance(c,str) else json.dumps(c))
        r=subprocess.run([sys.executable,str(W/'resumen_evals.py'),str(d),*args],cwd='/',capture_output=True,text=True,timeout=30)
        try:o=json.loads(r.stdout)
        except ValueError:o=None
        return r.returncode,o,r.stdout,r.stderr
Z=dict.fromkeys(('observed_benefit','regression','no_clear_benefit','inconclusive'),0)
def t_basico():
    c,o,*_=run({'a.json':rec(),'b.json':rec('p2',quality=10),'c.json':rec('p1','b',quality=None)}); assert c==0 and o['total']==3 and o['por_estado']=={**Z,'observed_benefit':1,'regression':1,'inconclusive':1}
def t_tarea():
    c,o,*_=run({'a.json':rec(),'b.json':rec('p1','b',quality=10)}); assert o['por_tarea']=={'a':{**Z,'observed_benefit':1},'b':{**Z,'regression':1}}
def t_vacio():
    c,o,*_=run({}); assert c==0 and o=={'total':0,'por_estado':Z,'por_tarea':{},'sinteticos_excluidos':0,'errores':[]}
def t_sint():
    c,o,*_=run({'a.json':rec(syn=True)}); assert c==0 and o['total']==0 and o['sinteticos_excluidos']==1 and o['por_tarea']=={}
def t_sint_incl():
    c,o,*_=run({'a.json':rec(syn=True)},'--incluir-sinteticos'); assert c==0 and o['total']==1 and o['sinteticos_excluidos']==0
def t_invalidos():
    c,o,*_=run({'a.json':'{','b.json':rec(),'c.json':b'\xff\xfe\x00','d.json':'[]'}); assert c==1 and o['total']==1 and [e['archivo'] for e in o['errores']]==['a.json','c.json','d.json']
def t_clave_dup():
    s=json.dumps(rec()); c,o,*_=run({'a.json':'{"pair_id":"x",'+s[1:]}); assert c==1 and o['total']==0 and len(o['errores'])==1
def t_sint_invalido():
    d=rec(syn=True); del d['policy']; c,o,*_=run({'a.json':d}); assert c==1 and o['sinteticos_excluidos']==0 and len(o['errores'])==1
def t_duplicado():
    c,o,*_=run({'a.json':rec(),'b.json':rec(quality=10)}); assert c==1 and o['total']==1 and o['por_estado']['observed_benefit']==1 and o['errores'][0]['archivo']=='b.json'
def t_no_dir():
    c,o,out,err=run({},missing=True); assert c==2 and out=='' and err.strip()
def t_subcarpeta():
    c,o,*_=run({'sub/a.json':rec(),'b.txt':'x'}); assert c==0 and o['total']==0
def t_dir_json():
    c,o,*_=run({'raro.json/x.txt':'x','z.json':rec()}); assert o is not None and o['total']==1
ok={}
for n,f in list(globals().items()):
    if n.startswith('t_'):
        try:f();ok[n]=True
        except Exception as e:ok[n]=False
print(json.dumps(ok))
