"""Evaluate selected production Lisp forms with a small test adapter.
Only the functions exercised here are modeled. No Autodesk runtime emulation.
Run python -m pip install sexpdata==1.0.2 then python tests/check.py [private-db.json]
"""
import math, operator as op, json, sys, re, itertools
from pathlib import Path
import sexpdata as sx
src=(Path(__file__).resolve().parents[1]/'CADCLEAN.lsp').read_text()
forms=sx.loads('('+src+')',nil=None)
defs={str(f[1]):f for f in forms if str(f[0])=='defun'}
assert len(defs)==45 and src.count('(entdel ')==1
assert all(n.startswith('cc:') or n=='c:CADCLEAN' for n in defs)
assert not re.search(r'\((command|vla-delete|entmod|entmake|vla-move)\b',src,re.I)
DCL='\n'.join(re.findall(r'^    "(.*)"\)?$',src,re.M)).replace('\\"','"')
assert DCL.count('{')==DCL.count('}')>10
assert set(re.findall(r'\((?:action_tile|set_tile|get_tile|mode_tile|start_list) "(\w+)"',src))<=set(re.findall(r'key="(\w+)"',DCL))
print('PASS parse, command namespace, deletion site, DCL key wiring')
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
class Block(dict):
    def __iter__(self):return iter(self['children'])
def setup():
    global hosts,blocks,layers,objs,settings
    hosts=[];blocks={};layers={'0':{62:7},'ice':{70:1},'lock':{70:4},'off':{62:-7}};objs={}
    settings={'DWGPREFIX':'C:/','DWGNAME':'clean.dwg','INSUNITS':4,'INSBASE':[0,0,0]}
    env.update({'cc:blocks':blocks,'cc:doc':'C:/clean.dwg','cc:dest':'C:/clean.dwg',
      'cc:source':'C:/source.dwg','cc:units':4,'cc:base':[0,0,0],'cc:removed':0,'cc:undo':None})
def add(h,p,typ='LINE',owner=None,extra=None):
    obj={5:h,0:typ,8:'0',10:p,'box':[p,[v+1 for v in p]]}
    obj.update(extra or {})
    (hosts if owner is None else owner['children']).append(obj)
    objs[h]=obj
    return obj
def scan():
    call('cc:scan')
    return env['cc:rows']
setup()
blocks['A']=Block(base=[1,1,0],children=[])
blocks['B']=Block(base=[0,0,0],children=[])
blocks['ref']={70:4}
add('child',[2,3,0],owner=blocks['A'])
add('inner',[10,20,0],'INSERT',blocks['B'],{2:'A',41:-2,42:3,50:math.pi/2})
add('one',[100,0,0],'INSERT',extra={2:'B'})
add('two',[200,0,0],'INSERT',extra={2:'B'})
add('xref',[500,500,0],'INSERT',extra={2:'ref','box':None})
for i in range(8):add(str(i),[i,0,0])
for layer in ['off','ice','lock']:add(layer,[2,0,0],extra={8:layer})
for h,ed in [('invisible',{60:1}),('data',{-3:1}),('reactor',{102:1}),('foreign',{330:2})]:
    add(h,[0,0,0],extra=ed)
victim=add('far',[0,1,10000])
rows=scan()
nested=[r for r in rows if r[0]=='child']
assert len(nested)==2
for i,r in enumerate(nested):
    assert math.dist(r[3][0],[101+100*i,16,0])<1e-7 and math.dist(r[3][1],[104+100*i,18,1])<1e-7
    assert not call('cc:safe',r)
assert 'OUTLIER?' in call('cc:reason',rows[-1])
assert 'XREF-unresolved' in rows[6][5] and not call('cc:safe',rows[6])
assert all(not call('cc:safe',r) for r in rows[-8:-1])
assert call('cc:safe',rows[-1])
print('PASS two placements, nested rotation/mirror/base/scale, Z outlier, xref, hidden/locked, metadata and owner gates')
before=env['cc:bounds'];keep=json.dumps(hosts[:-1])
answer=None
call('cc:remove',rows[-1]);assert 'far' in objs
answer='Yes'
for key,bad in [('cc:source',env['cc:dest']),('cc:units',1),('cc:undo',[1]),('cc:truncated',True),('cc:errors',1)]:
    old=env[key];env[key]=bad;call('cc:remove',rows[-1]);assert 'far' in objs;env[key]=old
# Mock erased objects disappear from the next ModelSpace enumeration.
ops['vla-get-modelspace']=lambda d:[o for o in hosts if o[5] in objs]
call('cc:remove',rows[-1])
assert 'far' not in objs and env['cc:removed']==1 and keep==json.dumps(hosts[:-1])
assert before[1][2]==10001 and env['cc:bounds'][1][2]==1
print('PASS simulated decline, identity, units, restore, incomplete scan and one confirmed erase; Z span 10001 -> 1, retained hosts unchanged')
# Record and reverse actual property-change forms against a mock object.
env.update({'cc:highlight':None,'cc:zoomed':None})
props={'Freeze':-1,'LayerOn':0,'Visible':0}
ops.update({'vlax-get-property':lambda o,k:o[k], 'vlax-put-property':lambda o,k,v:o.update({k:v})})
before=props.copy()
for key,old in before.items():call('cc:change',props,key,old,0 if old else -1)
assert props=={'Freeze':0,'LayerOn':-1,'Visible':-1}
call('cc:restore')
assert props==before and not env['cc:undo']
call('cc:change',props,'Visible',0,-1)
ops['vlax-put-property']=lambda *a:None
call('cc:restore')
assert env['cc:undo'] and not call('cc:copy-ok')
print('PASS simulated temporary reveal, reverse restore and save interlock on failed restore')
# A stricter list adapter makes stale row reads a test failure.
def nth(i,a):
    assert a and 0<=i<len(a),('invalid list access',i,a)
    return a[i]
tiles={}; disabled={}; saved=[]; events=[]; script=[]
def start():
    events.append('dialog')
    return script.pop(0)
noop=lambda *a:None
ops.update({'nth':nth,'itoa':str,'atoi':int,'rtos':lambda v,*a:str(v),
    'vl-string-search':lambda s,t:t.index(s) if s in t else None,
    'vl-remove-if-not':lambda f,items:[v for v in items if truth(call(f,v))] or None,
    'set_tile':tiles.__setitem__,'get_tile':tiles.__getitem__,'mode_tile':disabled.__setitem__,
    'start_list':noop,'end_list':noop,'add_list':noop,'action_tile':noop,
    'new_dialog':lambda *a:True,'start_dialog':start,'vl-file-size':lambda p:99,
    'vla-save':saved.append,'vl-princ-to-string':str,
    'vlax-3d-point':lambda p:p,'vla-zoomwindow':lambda *a:events.append('zoom'),
    'vla-zoomprevious':lambda *a:events.append('restore'),'redraw':noop,'grdraw':noop,
    'trans':lambda p,*a:p,'getstring':lambda *a:events.append('enter'),
    'vla-get-layers':lambda d:layers,'vlax-get-property':lambda o,k:o[str(k)],'vlax-put-property':lambda o,k,v:o.update({str(k):v})})
def ui(mode=0,q=''):
    env.update({'cc:index':0,'cc:q':q,'cc:mode':mode,'cc:id':1,'cc:undo':None,
                'cc:highlight':None,'cc:zoomed':None,'cc:app':'app'})
    tiles.update(filter=str(mode),query=q)
setup();ui();scan();call('cc:fill')
assert not env['cc:selected'] and all(disabled[k] for k in ['owner','loc','rev','remove'])
add('plain',[2,3,0]);scan()
for mode in range(6):
    ui(mode,'no-such-name');call('cc:fill');call('cc:select',88)
    assert not env['cc:selected'] and disabled['remove']
ui(2);call('cc:fill');assert not env['cc:selected']
ui();call('cc:fill');assert env['cc:selected'][0]=='plain'
print('PASS strict list adapter, empty model, six empty searches, zero hidden hits, stale index and reset')
# Reconstruct the NativeFixture geometry and flags with mock ModelSpace.
setup();ui()
for i in range(8):
    add('L'+str(i),[i,0,0],extra={'box':[[i,0,0],[i,10,0]]})
for i,k in enumerate(['off','ice','lock','0']):
    add('C'+str(i),[i+8,5,0],'CIRCLE',extra={8:k,60:int(i==3),'box':[[i+7.65,4.65,0],[i+8.35,5.35,0]]})
blocks['A']=Block(base=[1,1,0],children=[])
blocks['B']=Block(base=[0,0,0],children=[])
add('leaf',[2,3,0],owner=blocks['A'],extra={'box':[[2,3,0],[3,4,0]]})
add('nest',[10,20,0],'INSERT',blocks['B'],{2:'A',41:-2,42:3,50:math.pi/2})
for x in [100,200]:add('root'+str(x),[x,0,0],'INSERT',extra={2:'B','box':[[x+1,16,0],[x+4,18,0]]})
add('far',[10000,8000,500],extra={'box':[[10000,8000,500],[10001,8001,500]]})
assert len(scan())==19 and env['cc:bounds'][1]==[10001,8001,500]
ui(2);call('cc:fill');assert len(env['cc:view'])==4
layers['off'].update(Freeze=0,LayerOn=0)
ui(2,'C0');script[:]=[2,3,0];call('cc:run')
assert events==['dialog','zoom','enter','restore','dialog','zoom','enter','restore','dialog']
assert layers['off']['LayerOn']==0 and not saved
ui(0,'#far');script[:]=[4,1];answer='Yes';call('cc:run')
assert not env['cc:selected'] and disabled['remove'] and len(env['cc:rows'])==18
assert env['cc:bounds'][1]==[204,18,0] and saved==['C:/clean.dwg']
print('PASS fixture simulation 19 -> 18, four hidden/locked, Locate/Reveal/reopen, last result erased, save copy only; spans 10001/8001/500 -> 204/18/0')
ui(3,'leaf');call('cc:fill');call('cc:select',1);assert disabled['remove']
call('cc:owner');assert env['cc:selected'][0]=='root200'
call('cc:remove',env['cc:selected'])
assert 'root100' in objs and 'root200' not in objs and 'leaf' in objs
assert len([r for r in env['cc:rows'] if r[0]=='leaf'])==1
print('PASS nested owner navigation, explicit whole placement erase, other placement and shared child preserved')
setup();ui()
blocks['REF']={70:36}
for h in ['first','second','locked','meta','miss']:
    add(h,[10,0,0],'INSERT',extra={2:'REF'})
objs['locked'][8]='lock';objs['meta'][-3]=1;objs['miss']['box']=None
rows=scan()
assert [bool(call('cc:safe',r)) for r in rows]==[True,True,False,False,False]
for answer in [None,'No','invalid']:
    call('cc:remove',rows[0]);assert 'first' in objs
answer='Yes'
objs['first'][8]='lock';call('cc:remove',rows[0]);assert 'first' in objs
objs['first'][8]='0';call('cc:remove',rows[0])
assert len(scan())==4 and 'second' in objs and blocks=={'REF':{70:36}}
print('PASS simulated Xref placement: reject decline, invalid, stale, locked, metadata and missing bounds; erase one, sibling and definition retained')

if len(sys.argv)>1:
    setup()
    d=json.loads(Path(sys.argv[1]).read_text())
    def pt(p):return [p.get(k,0) for k in 'xyz']
    for l in d['tables']['LAYER']['entries']:
        layers[l['name']]={62:-1 if l['off'] else 1,70:int(l['frozen'])+4*int(l['locked'])}
    for b in d['tables']['BLOCK_RECORD']['entries']:
        blocks[b['name']]=Block({70:b['flags']},base=pt(b['basePoint']),children=[])
        for o in b['entities']:
            ed={8:o['layer'],60:int(not o['isVisible'])}
            p=pt(o.get('insertionPoint',o.get('startPoint',o.get('center',{}))))
            points=[pt(v) for v in o.get('vertices',[])]+[pt(v) for k,v in o.items() if k in ('startPoint','endPoint','center','definitionPoint')]
            ed['box']=[list(map(min,zip(*points))),list(map(max,zip(*points)))] if points else None
            if o['type']=='INSERT':
                ed.update({2:o['name'],41:o['xScale'],42:o['yScale'],43:o['zScale'],50:o['rotation'],210:pt(o['extrusionDirection'])})
            add(o['handle'],p,o['type'],None if b['name']=='*MODEL_SPACE' else blocks[b['name']],ed)
    rows=scan()
    xrefs=[r for r in rows if 'XREF-' in r[5]]
    assert len(hosts)==302 and len(xrefs)==2 and all(not call('cc:safe',r) for r in xrefs)
    assert sum(r[6]=='INSERT' and not r[1] for r in rows)==55
    assert max(r[2].count(' / ') for r in rows)==3
    assert all(not call('cc:safe',r) for r in rows if r[1])
    print('PARTIAL reference replay using decoded point fields, no native bounding boxes')
    print('Model',len(hosts),'occurrences',len(rows),'nested',len(rows)-len(hosts),'Xrefs',len(xrefs),'max depth 3')
    ui(2);call('cc:fill')
    print('Reference hidden/locked rows per decoded flags:',len(env['cc:view'] or []))
    # Substitute bounds and resolution only. The decoder has no reference geometry.
    for r in xrefs:
        obj=objs[r[0]]
        obj['box']=[[1,2,0],[3,4,0]]
        blocks[obj[2]][70]=36
    rows=scan()
    placements=[r for r in rows if call('cc:xrow',r)]
    assert len(placements)==2 and all(call('cc:safe',r) for r in placements)
    print('PASS two modeled resolved placement candidates with injected bounds (not native evidence)')
    # Optional strict comparison with the original extracted runtime.
if len(sys.argv)>2:
    original=sx.loads('('+Path(sys.argv[2]).read_text()+')',nil=None)
    defs={str(f[1]):f for f in original if str(f[0])=='defun'}
    for mode,query in [(2,''),(0,'#far')]:
        setup();ui(mode,query);add('A',[0,0,0])
        if query:
            add('far',[10000,0,0]);scan();call('cc:fill')
            answer='Yes';call('cc:remove',env['cc:selected'])
        else:scan()
        try:call('cc:fill')
        except AssertionError as err:
            assert err.args[0]==('invalid list access',0,None)
            print('Previous runtime strict list violation reproduced:', 'post-erase' if query else 'zero hidden hits')
        else:raise AssertionError('Old code did not reach expected list access')
