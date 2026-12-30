"""Generate exact games from scratch, without any previous risk tables."""
import json
from time import perf_counter as clock
from pathlib import Path
import sys
import csv
from io import StringIO
from solve import solve

if not __debug__:
    raise RuntimeError('Assertions must be enabled')


def run(cases):
    out=[]
    for n,m in cases:
        t=clock()
        row=solve(n,n-2,m)
        out.append(row)
        print(n,m,row['columns'],row['rows'],row['risk'],round(clock()-t,3),flush=True)
    return out


if __name__=='__main__':
    cases=([(n,m) for n in range(4,8) for m in range(1,8)]+
           [(8,m) for m in range(1,5)]+[(9,3),(6,8),(7,8)])
    cases=sorted(cases)
    out=run(cases)
    folder=Path(__file__).resolve().parents[1]/'data'
    keys=['n','k','m','q','risk','ratio','moments','rows','columns']
    buf=StringIO()
    t=csv.writer(buf,lineterminator='\n')
    t.writerow(keys)
    for row in out:
        t.writerow([row[k] for k in keys])
    paths={'games.csv':buf.getvalue(),'games.json':json.dumps(out,indent=1)+'\n'}
    for dest,val in paths.items():
        p=folder/dest
        if sys.argv[1:]==['--write']:
            p.write_text(val)
        else:
            assert not sys.argv[1:]
            assert p.read_text()==val
