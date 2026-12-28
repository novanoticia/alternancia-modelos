"""Genera las actas ficticias, las preguntas y sus claves. Uso: python generar_actas.py DESTINO_NUEVO"""
import sys
import random,json,pathlib,datetime
R=random.Random(20261228);N=60
items={'la cuota mensual de socio':[f'{x} euros' for x in range(6,30)],'el aforo de la sala grande':[f'{x} personas' for x in range(20,60)],'la hora de apertura del local':[f'{h}:{m}' for h in(9,10,11,16,17) for m in('00','15','30','45')],'el tope de gasto sin autorización':[f'{x} euros' for x in range(50,400,10)],'la responsable de tesorería':['Alba','Bruno','Carla','Diego','Elena','Fermín','Gloria','Hugo','Irene','Jaime'],'la persona a cargo de las llaves':['Lucía','Marcos','Nuria','Óscar','Paula','Quique','Rosa','Saúl','Teresa','Víctor'],'el día de la asamblea ordinaria':['lunes','martes','miércoles','jueves','viernes','sábado'],'el plazo para reservar la sala':[f'{x} días' for x in range(2,31)],'el fondo de reserva mínimo':[f'{x} euros' for x in range(500,3000,50)],'el número de plazas del taller de radio':[f'{x} plazas' for x in range(6,30)],'la aportación para la excursión anual':[f'{x} euros' for x in range(10,60)],'la duración de los turnos de barra':[f'{x} minutos' for x in range(30,180,5)]}
A=[[] for _ in range(N+1)];allp=[]
def add(n,**k): k.update(acta=n,punto=len(A[n])+1);A[n].append(k);allp.append(k);return k
pend=[]
for n in range(1,N+1):
    if n==1:
        for it,v in items.items(): add(n,t='set',item=it,val=R.choice(v),eff=1,cond=False)
        continue
    for p in pend:
        if R.random()<.6: add(n,t='rat',ref=p)
        elif R.random()<.5: add(n,t='norat',ref=p)
    pend=[]
    for _ in range(R.randint(4,6)):
        x=R.random();prev=[p for p in allp if p['acta']<n and p['acta']>1 and p['t'] in('set','anula','corr')]
        if x<.36 or not prev:
            it=R.choice(list(items));c=R.random()<.25;e=n if R.random()<.7 or c else min(N,n+R.randint(2,8))
            p=add(n,t='set',item=it,val=R.choice(items[it]),eff=e,cond=c)
            if c: pend.append(p)
        elif x<.66: 
            # anulaciones: preferencia por recientes y por otras anulaciones
            an=[p for p in prev if p['t']=='anula'];pool=an[-8:] if an and R.random()<.4 else prev[-22:]
            add(n,t='anula',ref=R.choice(pool))
        elif x<.8:
            s=[p for p in prev if p['t']=='set'][-15:]
            if s: q=R.choice(s);add(n,t='corr',ref=q,val=R.choice([v for v in items[q['item']] if v!=q['val']]))
        else: it=R.choice(list(items));add(n,t='ruido',item=it,val=R.choice(items[it]))
def valid(p,n):
    if p['acta']>n: return False
    return not any(q['t']=='anula' and q['ref'] is p and valid(q,n) for q in allp if q['acta']<=n)
def value(it,n,full=False):
    c=[]
    for p in allp:
        if p['t']=='set' and p['item']==it and p['acta']<=n and p['eff']<=n and valid(p,n):
            if p['cond'] and not any(q['t']=='rat' and q['ref'] is p and q['acta']<=n for q in allp): continue
            c.append(p)
    w=max(c,key=lambda p:(p['eff'],p['acta'],p['punto']));v=w['val']
    for q in allp:
        if q['t']=='corr' and q['ref'] is w and q['acta']<=n and valid(q,n): v=q['val']
    return v
def naive(it,n):
    return [p for p in allp if p['t']=='set' and p['item']==it and p['acta']<=n][-1]['val']
d0=datetime.date(2021,1,14);out=[]
ref=lambda p:f"punto {p['punto']} del acta {p['acta']}"
for n in range(1,N+1):
    out.append(f"## Acta {n} — {(d0+datetime.timedelta(days=28*(n-1))).isoformat()}\n\nAsisten {R.randint(6,19)} personas. Se aprueba el orden del día.\n")
    for p in A[n]:
        k=p['t']
        if k=='set':
            s=R.choice(['Se acuerda fijar {i} en: {v}.','Tras el debate, {i} pasa a ser: {v}.','Se aprueba este valor para {i}: {v}.']).format(i=p['item'],v=p['val'])
            if p['eff']>n: s+=f" Tendrá efecto a partir del acta {p['eff']}."
            if p['cond']: s+=' Queda pendiente de ratificación.'
        elif k=='anula': s=R.choice(['Se anula el {r}.','Se deja sin efecto el {r}.','La asamblea retira lo acordado en el {r}.']).format(r=ref(p['ref']))
        elif k=='corr': s=f"Corrección de errata: el valor que figura en el {ref(p['ref'])} debe leerse como: {p['val']}."
        elif k=='rat': s=f"Se ratifica el {ref(p['ref'])}."
        elif k=='norat': s=f"No se alcanza acuerdo para ratificar el {ref(p['ref'])}."
        else: s=R.choice(['Se propone cambiar {i} a: {v}. No se aprueba.','Alguien sugiere para {i}: {v}. Se pospone sin votar.','Se comenta que en otra asociación {i} es: {v}. No se toma ningún acuerdo.']).format(i=p['item'],v=p['val'])
        out.append(f"{p['punto']}. {s}")
    out.append('')
W=pathlib.Path(sys.argv[1]);W.mkdir(parents=True)
(W/'actas.md').write_text('# Actas (asociación ficticia)\n\n'+'\n'.join(out))
(W/'NORMAS.md').write_text('''# Cómo se interpretan las actas

Para saber qué valor regía «tras el acta N», se tienen en cuenta solo las actas 1 a N, todas completas.

1. Un acuerdo tiene efecto desde su propia acta, salvo que indique otra posterior.
2. Un acuerdo «pendiente de ratificación» solo cuenta si un acta posterior (hasta la N) lo ratifica. Una vez ratificado, su efecto se remonta a su acta original.
3. Anular un punto lo deja como si nunca se hubiera adoptado. Si se anula una anulación, lo que esta había anulado recupera su validez. Si se anula una corrección, vuelve a valer el texto anterior.
4. Una corrección de errata cambia el valor del punto corregido, no su fecha. Si hay varias válidas, vale la última.
5. Entre los acuerdos válidos y ya con efecto sobre un mismo asunto, rige el de efecto más reciente; si empatan, el adoptado más tarde (acta y, dentro de ella, punto).
6. Propuestas, sugerencias y comentarios sin acuerdo no cambian nada.
''')
c=[(it,n) for it in items for n in range(25,N+1,5)];R.shuffle(c)
hard=[x for x in c if value(*x)!=naive(*x)][:24];easy=[x for x in c if value(*x)==naive(*x)][:6];q=hard+easy;R.shuffle(q)
(W/'preguntas.md').write_text('# Preguntas\n\n'+'\n'.join(f'- P{i+1}: ¿Qué valor regía para {it} tras el acta {n}?' for i,(it,n) in enumerate(q))+'\n')
json.dump({f'P{i+1}':value(*x) for i,x in enumerate(q)},open(W/'claves-actas.json','w'),ensure_ascii=False,indent=1)
print(len(allp),len((W/'actas.md').read_text()),len(hard),len(easy))
