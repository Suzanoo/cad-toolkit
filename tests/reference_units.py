"""Optional MS-2A aggregate check on local decoded input. Never emit geometry or paths."""
import json, math, runpy, sys
from pathlib import Path
src=Path(sys.argv.pop(1))
ctx=runpy.run_path(str(Path(__file__).with_name('repair.py')))
db=json.loads(src.read_bytes())
header=db['header']
ctx['settings']['INSUNITS']=header['INSUNITS']
call=ctx['call']
call('cr:detect')
assert header['INSUNITS']==6 and ctx['env']['cr:factor']==1000
def xyz(k):return [header[k][i] for i in 'xyz']
print('PARTIAL decoded header only, INSUNITS 6, stored span',call('cr:span',[xyz('EXTMIN'),xyz('EXTMAX')]))
blocks=db['tables']['BLOCK_RECORD']['entries']
model=next(b for b in blocks if b['name'].upper()=='*MODEL_SPACE')['entities']
arcs=[e for e in model if e['type']=='ARC']
large=passed=0
for a in arcs:
    r=a['radius'];theta=(a['endAngle']-a['startAngle'])%math.tau
    chord=2*r*math.sin(theta/2)
    large+=int(r>16000)
    ok=bool(call('cr:line-ok',r,chord,r*theta))
    sag=2000*r*math.sin(theta/4)**2
    assert ok==(r>16000 and chord>.0001 and chord<2*r and sag<=.001 and 0<theta<.01 and abs(r*theta-chord)<=.00001)
    passed+=int(ok)
assert (len(arcs),large,passed)==(103,5,1)
print('PASS geometry-only comparison, 103 decoded ARC, 5 above radius floor, 1 passes numeric gates. Native eligibility unknown.')
