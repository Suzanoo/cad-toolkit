"""Evaluate selected production Lisp forms with a small test adapter.
Only the functions exercised here are modeled. No Autodesk runtime emulation.
Run python -m pip install sexpdata==1.0.2 then python tests/repair.py [private-replay.json]
"""
import math, operator as op, json, sys, re, itertools
from pathlib import Path
import sexpdata as sx
src=(Path(__file__).resolve().parents[1]/'CADREPAIR.lsp').read_text()
forms=sx.loads('('+src+')',nil=None)
defs={str(f[1]):f for f in forms if str(f[0])=='defun'}
assert len(defs)==47
assert {n for n in defs if n.startswith('c:')}=={'c:CADREPAIR','c:CADRELINK'}
assert src.count('(vla-delete ')==1 and src.count('(vla-save ')==1
env={'nil':None,'T':True,':vlax-true':-1,':vlax-false':0}
def truth(x): return x is not None and x is not False and x!=[]
def seq(items):
    val=None
    for x in items:val=ev(x)
    return val
def ev(x):
    if isinstance(x,sx.Symbol):return env[str(x)]
    if isinstance(x,sx.Quoted):return x[0]
    if not isinstance(x,list):return x
    n=str(x[0]);a=x[1:]
    if n=='while':
        while truth(ev(a[0])):seq(a[1:])
        return None
    if n=='if':return ev(a[1]) if truth(ev(a[0])) else (ev(a[2]) if len(a)>2 else None)
    if n=='and':return all(truth(ev(z)) for z in a)
    if n=='or':return any(truth(ev(z)) for z in a)
    if n=='cond':
        for z in a:
            test=ev(z[0])
            if truth(test):return seq(z[1:]) if len(z)>1 else test
        return None
    if n=='progn':return seq(a)
    if n=='setq':
        assert len(a)%2==0
        for k,v in zip(a[::2],a[1::2]):env[str(k)]=val=ev(v)
        return val
    if n in ('foreach','vlax-for'):
        val=None
        for z in ev(a[1]) or []:
            env[str(a[0])]=z
            val=seq(a[2:])
        return val
    return call(n,*[ev(v) for v in a])
def call(n,*args):
    if isinstance(n,list):f=[None,None]+n[1:]
    else:
        n=str(n)
        if n in ops:return ops[n](*args)
        if re.fullmatch('c[ad]+r',n):
            v=args[0]
            for k in n[-2:0:-1]:v=(v[0] if k=='a' else v[1:]) if v else None
            return v
        f=defs[n]
    keys=list(map(str,f[2])); arity=keys.index('/') if '/' in keys else len(keys)
    assert arity==len(args),(n,keys,args)
    saved={k:env.get(k) for k in keys}
    env.update(dict.fromkeys(keys));env.update(zip(keys,args))
    try:return seq(f[3:])
    finally:env.update(saved)
ops={'+':lambda *a:sum(a),'-':op.sub,'*':lambda *a:math.prod(a),'/':op.truediv,
     '=':op.eq,'/=':op.ne,'>':op.gt,'>=':op.ge,'<':op.lt,'1+':lambda a:a+1,
     'list':lambda *a:list(a),'cons':lambda a,b:[a]+(b or []),'nth':lambda i,a:a[i] if a and len(a)>i else None,
     'mapcar':lambda f,*a:[call(f,*v) for v in zip(*a)],'max':max,'min':min,
     'equal':lambda a,b,*tol:abs(a-b)<=tol[0] if tol and isinstance(a,(int,float)) else a==b,
     'distance':math.dist,'member':lambda v,a:v in (a or []),'fix':int,'length':lambda a:len(a or []),
     'not':lambda v:not truth(v),'null':lambda v:not truth(v),'logand':op.and_,
     'vl-sort-i':lambda a,f:sorted(range(len(a)),key=a.__getitem__),
     'strcat':lambda *a:''.join(a),'strcase':str.upper,'reverse':lambda a:list(reversed(a or [])),
     'sin':math.sin,'cos':math.cos,'trans':lambda p,n,*a:p if n==[0,0,1] else 1/0,
     'vlax-safearray->list':lambda a:a,'vlax-variant-value':lambda a:a,
     'vla-get-origin':lambda a:a['base'],'cc:d':lambda k,d,v:d.get(k,v),
     'assoc':lambda k,d:([k]+(d[k] if isinstance(d[k],list) else [d[k]])) if k in d else None,'vl-catch-all-apply':lambda f,a:call(f,*a),
     'vl-catch-all-error-p':lambda a:False,'vlax-vla-object->ename':lambda a:a[5],
     'vlax-ename->vla-object':lambda h:objs[h],'entget':lambda h,*a:objs.get(h),
     'vla-get-modelspace':lambda d:hosts,'vla-get-ownerid':lambda o:o.get(330,1),
     'vla-get-objectid':lambda o:1,'cc:box':lambda o:o.get('box'),
     'tblsearch':lambda k,n:layers.get(n) if k=='LAYER' else blocks.get(n),
     'vla-item':lambda a,n:a[n],'vla-get-isdynamicblock':lambda o:o.get('dynamic',0),
     'princ':lambda *a:None,'initget':lambda *a:None,'getkword':lambda *a:answer,
     'entdel':lambda h:objs.pop(h),'vla-regen':lambda *a:None,'alert':lambda *a:None,
     'vla-get-fullname':lambda d:d,'getvar':lambda k:settings[k]}
ops.update({'abs':abs,'sqrt':math.sqrt,'<=':op.le,'append':lambda a,b:(a or [])+(b or []),
    'substr':lambda s,i,n:s[i-1:i-1+n],'1+':lambda a:a+1,'strcase':str.upper,
    'assoc':lambda k,a:next((x for x in (a or []) if x[0]==k),None),
    'cr:obj':lambda h:objects[h],'cr:eligible':lambda o:o.get('eligible',True),
    'vla-get-associativehatch':lambda o:o.get('assoc',0),
    'vla-get-name':lambda o:o['name'] if isinstance(o,dict) else 'shared','vla-get-blocks':lambda d:blocks,
    'vla-get-modelspace':lambda d:arcs,'vla-get-isxref':lambda b:0,
    'vla-get-objectname':lambda o:o['kind'],'vla-get-handle':lambda o:o['handle'],
    'vla-get-layer':lambda o:o['layer'],'cr:unique':lambda b:len(b)>0 and not shared,
    'vla-get-radius':lambda o:o['r'],'vlax-curve-getStartPoint':lambda o:o['a'],
    'vlax-curve-getEndPoint':lambda o:o['b'],'vla-get-arclength':lambda o:o['length'],
    'vla-get-normal':lambda o:[0,0,1],'vla-get-thickness':lambda o:0.0})
for k in 'xyz':ops['vla-get-'+k+'scalefactor']=lambda o,k=k:o.get(k+'Scale',1)
env.update({'cr:doc':'copy','cr:copy':'copy','cr:source':'source','cr:base':[0,0,0]})
settings={'DWGPREFIX':'','DWGNAME':'copy','INSUNITS':4,'INSBASE':[0,0,0]}
def fail():raise ValueError('stopped')
ops.update({'type':lambda v:sx.Symbol('INT' if type(v) is int else 'OTHER'),
            'eq':op.eq,'1-':lambda v:v-1,'itoa':str,'rtos':lambda x,m,n:f'{x:.{n}f}',
            'vla-get-units':lambda b:b.get('units',4)})
ops['exit']=fail
call('cr:detect')
call('cr:guard')
for key,val in [('DWGNAME','source'),('INSUNITS',1),('INSBASE',[0,1,2])]:
    orig=settings[key];settings[key]=val
    try:call('cr:guard')
    except ValueError:pass
    else:raise AssertionError('guard')
    settings[key]=orig
print('PASS syntax, command isolation, wrong active path, units and base rejected')
assert not call('cr:band',[1]*19)
for bias in [0,123456789]:
    band=call('cr:band',[bias+i for i in range(100)])
    assert not call('cr:outside',bias-1,bias+500000,band)
    assert call('cr:outside',bias+500000,bias+500010,band)
assert call('cr:line-ok',28e9,1962.6,1962.6)
assert not call('cr:line-ok',20e6,1900,1900)
assert not call('cr:line-ok',28e9,1962.6,28e9*6)
assert not call('cr:line-ok',1e5,1,1)
print('PASS survey translation, crossing geometry, small sample, arc deviation and major sweep gates')
# Model DXF dotted pairs separately from the Lisp lists.
class Pair:
    def __init__(self,value):self.value=value
ops['assoc']=lambda k,a: (Pair(a[k]) if k in a else None) if isinstance(a,dict) else next((x for x in (a or []) if x[0]==k),None)
ops['cdr']=lambda x:x.value if isinstance(x,Pair) else x[1:] if x else None
def hatch(o):
    data={0:'HATCH',71:abs(o.get('assoc',0)),102:'{ACAD_XDICTIONARY',360:'dict'}
    data[-3]=[[x['appName']] for x in o.get('xdata',[])]
    return call('cr:hatch-gate',data,o.get('locked',False))
ops['cr:hatch-reason']=hatch
assert not hatch({'xdata':[{'appName':'GradientColor1ACI'},{'appName':'ACAD'}]})
assert hatch({'assoc':1}) and hatch({'locked':True}) and hatch({'xdata':[{'appName':'SURVEY'}]})
assert call('cr:hatch-gate',{0:'HATCH'},False)
print('PASS DXF flag and metadata tests: ordinary extension data allowed, unknown/linked/locked/custom held')
def plan(rows):
    for k,axis in enumerate(['cr:xs','cr:ys']):
        env[axis]=[(lo[k]+hi[k])/2 for _,_,(lo,hi),_ in rows]
    return call('cr:plan',rows)
def arc(h,r,c):
    return dict(handle=h,kind='AcDbArc',r=r,a=[0,0,0],b=[c,0,0],length=c,layer='A')
blocks={'fixture':[arc('arc',28e9,1962.6)]};arcs=[];shared=False
objects={'block':dict(name='fixture'),'point':{},'hatch':{},'assoc':{'assoc':-1},'locked':{'eligible':False,'locked':True}}
rows=[[str(i),'AcDbLine',[[i,i,0],[i+1,i+2,0]],'A'] for i in range(30)]
rows.append(['block','AcDbBlockReference',[[0,0,0],[10,10,0]],'B'])
for h in ['point','hatch','assoc','locked']:
    rows.append([h,'AcDbPoint' if h=='point' else 'AcDbHatch',[[0,300000,0],[1,300001,0]],'A'])
ids=lambda items:{v[0] for v in items}
assert ids(plan(rows))=={'point','hatch','arc'}
shared=True
assert ids(plan(rows))=={'point','hatch'}
shared=False
objects['block']['xScale']=2
assert ids(plan(rows))=={'point','hatch'}
print('PASS proposal list, protected and associative exclusions, shared and scaled definition exclusion')
# A compact group, remote and medium satellites, near marker and a unique nearby hatch.
rows=[[str(i),'AcDbLine',[[i*10,i*100,0],[i*10+1,i*100+1,0]],'A'] for i in range(300)]
objects={};blocks={}
for h,x,y,w in [('remote',0,350000,10),('near',0,51000,10),('odd',0,52000,13),('inside',0,15000,10)]:
    rows.append([h,'AcDbHatch',[[x,y,0],[x+w,y+50,0]],'A']);objects[h]={}
assert ids(plan(rows))=={'remote','near'}
assert ids(plan([[h,t,[[x+9e6,y-8e6,z] for x,y,z in b],l] for h,t,b,l in rows]))=={'remote','near'}
print('PASS second fence, unmatched moderate hatch held, interior copy retained, translated survey fixture')
if len(sys.argv)>1:
    data=json.loads(Path(sys.argv[1]).read_text())
    objects=data['objects'];blocks=data['blocks'];rows=data['rows']
    hits=plan(rows)
    assert ids(hits)==set(data['expected']),ids(hits)
    picked=call('cr:predict',rows,hits)
    assert len([x for x in hits if x[1]=='REMOVE'])==8 and len(hits)==9
    print('PASS partial private replay on',len(rows),'direct records: eight removals, one chord')
    print('Modeled XY after, mm:',[round(b-a,3) for a,b in zip(*picked)][:2])
    print('Modeled chord deviation, mm:',next(x[4][2] for x in hits if x[1]=='LINE'))
    assert sum(x[4][1]=='AcDbHatch' for x in hits if x[1]=='REMOVE')==5
    partial=[r for r in rows if r[1]!='AcDbPoint' or r[0] not in ids(hits)]
    for key in blocks:blocks[key]=[v for v in blocks[key] if v['handle'] not in ids(hits)]
    kept=[r for r in rows if r[0] not in ids(hits)]
    assert len(plan(partial))==5 and not plan(kept)
    print('PASS modeled prior partial output: five hatch proposals; retained model: no additional proposals')
# Run actual erase, chord and host paths with instrumented active-document services.
def validate(f):
    if not isinstance(f,list) or not f:return
    if str(f[0])=='setq':assert len(f)%2==1
    if str(f[0])=='if':assert len(f) in (3,4)
    for x in f:validate(x)
validate(forms)
for expr in re.findall(r'\(action_tile "[^"]+" "([^"]*)"\)',src):
    validate(sx.loads(expr,nil=None))
events=[]
def new_line(owner,a,b):
    objects['ln']=dict(handle='ln',a=a,b=b,layer='A',kind='AcDbLine')
    return objects['ln']
def delete(o):
    events.append(('erase',o['handle']))
    objects.pop(o['handle'])
def saveas(doc,path):
    events.append(('copy',path))
    env['cr:doc']=path
    settings['DWGNAME']=path
objects={'pt':dict(handle='pt',kind='AcDbPoint',layer='P'),'arc':arc('arc',28e9,1962.6)}
env.update({'cr:lines':None,'cr:removed':0,'cr:chosen':None,'cr:source':'source.dwg'})
ops.update({'vla-addline':new_line,'vlax-3d-point':lambda a:a,
    'vlax-property-available-p':lambda *a:False,
    'vlax-vla-object->ename':lambda o:o['handle'],'entget':lambda en:objects.get(en),
    'vla-delete':delete,'vla-saveas':saveas,'findfile':lambda p:p if p in ['source_REPAIRED.dwg','old.dwg','new.dwg'] else None,
    'vl-file-directory-p':lambda p:False,'vl-filename-base':lambda p:p[:-4],'itoa':str})
call('cr:saveas','_REPAIRED')
assert env['cr:copy']=='source_REPAIRED_1.dwg'
call('cr:apply',['pt','REMOVE','P',None,['pt','AcDbPoint']])
call('cr:apply',['arc','LINE','A',None,call('cr:arc-data',objects['arc'])])
assert list(objects)==['ln'] and env['cr:removed']==1 and events[0][0]=='copy'
assert objects['ln']['a']==[0,0,0] and objects['ln']['b']==[1962.6,0,0]
print('PASS mocked non-overwrite, copy before erase, point removal and arc replacement endpoints')
env['cr:hatches']=0
objects['fill']={'kind':'AcDbHatch','handle':'fill','layer':'A'}
box=[[0,0,0],[3,4,0]]
ops['cr:box']=lambda obj:box
ops['entdel']=lambda en:objects.pop(en,None)
call('cr:apply',['fill','REMOVE','A',None,['fill','AcDbHatch',box]])
assert env['cr:hatches']==1 and 'fill' not in objects
print('PASS native erase branch simulated, readback and counter')
objects={'host':{'name':'REF','kind':'AcDbBlockReference','handle':'host'}};blocks={'REF':{'name':'REF','path':'old.dwg'}}
env.update({'cr:source':'host.dwg','cr:rows':[['host','AcDbBlockReference']]})
ops.update({'entsel':lambda prompt:['host'],'vlax-ename->vla-object':lambda en:objects[en],'vl-filename-extension':lambda s:'.dwg','getfiled':lambda *a:'new.dwg','vla-get-path':lambda b:b['path'],
    'cr:resolve':lambda p:p,'cr:pose':lambda o:[1,2,3],'vla-get-isxref':lambda b:-1,
    'vla-put-path':lambda b,p:b.update(path=p),'vla-reload':lambda b:events.append(('reload',b['path'])),
    'vla-get-xrefdatabase':lambda b:True,'cr:finish':lambda:events.append(('finish',env['cr:copy']))})
answer=None;events.clear();call('cr:host-job');assert not events
answer='Yes';call('cr:host-job')
assert events==[('copy','host_REVIT.dwg'),('reload','new.dwg'),('finish','host_REVIT.dwg')]
print('PASS mocked host decline and confirm, new host before repath, reload then finish')
assert 'vl-bb-' not in src and 'value=\\"0\\"' in src
events.clear()
blocks['REF']['path']='old.dwg'
for invalid in [None,'old.dwg','host.dwg']:
    ops['getfiled']=lambda *args:invalid
    try:call('cr:host-job')
    except ValueError:pass
    else:raise AssertionError('invalid replacement reached save')
    assert not events
ops['getfiled']=lambda *args:'new.dwg'
shared=True
try:call('cr:host-job')
except ValueError:pass
else:raise AssertionError('shared placement accepted')
assert not events
print('PASS no session dependency, cancelled/same/self/shared path guards, audit opt-in')
env.update({'cr:copy':'copy','cr:doc':'copy'})
settings['DWGNAME']='copy'
objects['stale']=dict(handle='stale',kind='AcDbHatch',layer='A')
for invalid in ['changed','linked','locked']:
    objects['stale'].update(assoc=int(invalid=='linked'),locked=invalid=='locked')
    proposed=[[1,0,0],[3,4,0]] if invalid=='changed' else box
    try:call('cr:apply',['stale','REMOVE','A',None,['stale','AcDbHatch',proposed]])
    except ValueError:pass
    else:raise AssertionError('invalid hatch reached erase')
    assert 'stale' in objects
print('PASS hatch pre-erase revalidation: changed box, associative or locked')
# MS-2A. Exercise production forms in the same adapter. Physical oracle in mm.
from copy import deepcopy
def close(a,b,tol):
    if isinstance(a,list) and isinstance(b,list):
        return len(a)==len(b) and all(close(x,y,tol) for x,y in zip(a,b))
    return abs(a-b)<=tol if isinstance(a,(int,float)) and isinstance(b,(int,float)) else a==b
ops['equal']=lambda a,b,tol=0:close(a,b,tol)
def rejected(fn,*args):
    try:call(fn,*args)
    except ValueError:return
    raise AssertionError(fn+' did not stop')
assert not re.search(r'\((setvar|vla-scaleentity|vla-put-units)\b',src,re.I)
for invalid in [None,0,-1,25,999,4.5,'6']:
    settings['INSUNITS']=invalid
    rejected('cr:detect')
print('PASS no unit write/scale, reject missing, unitless, unknown and malformed codes')
survey=1200000/3937
factors=[25.4,304.8,1609344,1,10,1000,1e6,25.4/1e6,25.4/1000,914.4,
         1e-7,1e-6,.001,100,10000,100000,1e12,149597870700000,299792458*31557600*1000,
         149597870700000*648000/math.pi,survey,survey/12,survey*3,survey*5280]
shared=False
ops['vla-get-isxref']=lambda b:0
ops['vlax-ename->vla-object']=lambda h:objects[h]
for code,factor in enumerate(factors,1):
    settings.update(INSUNITS=code,INSBASE=[12345/factor,-45678/factor,0],DWGNAME='copy')
    env.update({'cr:doc':'copy','cr:copy':'copy','cr:base':settings['INSBASE'][:],'cr:source':'src.dwg'})
    call('cr:detect')
    assert math.isclose(env['cr:factor'],factor,rel_tol=1e-14)
    def du(x):return x/factor
    assert call('cr:span',[[du(-300),0,0],[du(700),du(2000),du(25)]])=='1000.0 x 2000.0 x 25.00 mm'
    for fn,dist in [('cr:band',150000),('cr:core',5000)]:
        band=call(fn,[0]*120)
        for d in [dist-0.01,dist+0.01]:
            assert bool(call('cr:outside',du(d),du(d+1),band))==(d>dist)
    for r,c,delta,ok in [(15999999,1,0,False),(16000001,.099,0,False),(16000001,.101,0,True),
                         (28e9,1962.6,0,True),(28e9,1962.6,.011,False),(28e9,16000,0,False)]:
        assert bool(call('cr:line-ok',du(r),du(c),du(c+delta)))==ok
    def boxat(x,y,w):return [[du(9e6+x),du(y-8e6),0],[du(9e6+x+w),du(y+50-8e6),0]]
    rows=[[str(i),'AcDbLine',boxat(i*10,i*100,1),'A'] for i in range(300)]
    objects={};arcs=[];blocks={'test':[arc('curve',du(28e9),du(1962.6))]}
    for h,y,w in [('outer',350000,10),('similar',51000,10.09),('odd',52000,10.25),('inside',15000,10)]:
        rows.append([h,'AcDbHatch',boxat(0,y,w),'A']);objects[h]={}
    rows.extend([['pt','AcDbPoint',boxat(0,-400000,0),'P'],['ref','AcDbBlockReference',boxat(0,5,10),'B']])
    objects.update(pt={},ref={'name':'test'})
    before=deepcopy(rows)
    hits=plan(rows)
    assert ids(hits)=={'outer','similar','pt','curve'},(code,ids(hits))
    assert before==rows and '0.0000172 mm' in call('cr:label',next(x for x in hits if x[0]=='curve'))
    assert '9000000.0, -7650000.0' in call('cr:label',next(x for x in hits if x[0]=='outer'))
    objects['ref']['yScale']=2
    assert 'curve' not in ids(plan(rows))
    call('cr:guard')
    settings['INSUNITS']=4 if code!=4 else 6
    events.clear();rejected('cr:guard');rejected('cr:saveas','_REPAIRED');assert not events
    settings['INSUNITS']=code
    call('cr:saveas','_REPAIRED')
    objects['curve']=blocks['test'][0]
    call('cr:apply',['curve','LINE','A',None,call('cr:arc-data',objects['curve'])])
    assert objects['ln']['b']==[du(1962.6),0,0] and settings['INSBASE']==env['cr:base']
    assert settings['INSUNITS']==code
    pose=[[10,0,0,0],[41,1],[50,0]]
    assert call('cr:same-pose',pose,deepcopy(pose))
    assert not call('cr:same-pose',pose,[[10,du(1e-6),0,0],*pose[1:]])
    assert not call('cr:same-pose',pose,[pose[0],[41,1],[50,.001]])
print('PASS 24 unit codes: fences, sag/chord, dimensions, survey translation, unit-scale block, native-coordinate line, copy guards and pose')
objects={'host':{'name':'REF','kind':'AcDbBlockReference','handle':'host'}}
ops['vla-get-isxref']=lambda b:-1
shared=False
for start,end in [(4,4),(4,6),(0,4)]:
    blocks={'REF':{'name':'REF','path':'old.dwg','units':start}}
    ops['vla-reload']=lambda b:b.update(units=end)
    settings.update(INSUNITS=6,DWGNAME='host.dwg')
    env.update({'cr:doc':'host.dwg','cr:source':'host.dwg'})
    call('cr:detect');events.clear()
    if start==end:
        call('cr:host-job')
        assert events[-1][0]=='finish'
    else:
        rejected('cr:host-job')
        assert not any(x[0]=='finish' for x in events)
        if not start:assert not events
print('PASS metre host with mm Xref, reject changed reference units before final save and unknown units before copy')
