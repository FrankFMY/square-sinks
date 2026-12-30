"""Verify every schedule against all link counts at both endpoints."""
import csv
import json
from pathlib import Path
from fractions import Fraction as F
from math import lcm
import sys
from score import score, require, analytic_h

DATA = Path(__file__).resolve().parents[1] / 'data'
PREFIX = F(473,1024)


def check_dimension(n, schedules):
    bs = range(1,n-1)
    ranks = {n-k for row in schedules for k,m in row[2]}
    ranks.update(n-row[3]-1 for row in schedules if row[3]>=0)
    require(min(ranks)>=1 and max(ranks)<=n,n)
    D = lcm(*(score(n,K,b).denominator for b in bs for K in ranks))
    A = {n-K:[int(score(n,K,b)*D) for b in bs] for K in ranks}
    end = analytic_h(n)
    checks = 0
    for left,right,pairs,v in schedules:
        left,right = F(left),F(right)
        require(left==end and right>left, 'chain',n,left,right)
        C = sum(m for k,m in pairs)
        j = C.bit_length()-1
        require(C==1<<j and 0<=j<=n-2, 'split',n,C)
        require(all(type(k) is int and 0<=k<=n-1-j and type(m) is int and m>0
                    for k,m in pairs), 'block',n,pairs)
        require(v==-1 or (0<=v<n-1-j and any(k==v for k,m in pairs)),n,v)
        t = sum(k*m for k,m in pairs)
        whole = [sum(m*A[k][i] for k,m in pairs) for i in range(len(bs))]
        for h in (left,right):
            if v==-1:
                f = (F(t,C)-h)/2
                require(0<=f<=1,n,h,f)
                # Full crossing observation gives clean exterior mass at least
                # (n-b)/(2n), and the target at this endpoint uses h=t/C-2.
                other = [D*(C*(n-2*b+1)-t) for b in bs]
            else:
                f = C*h-t
                require(0<=f<=1,n,h,f)
                other = [u-x+y for u,x,y in zip(whole,A[v],A[v+1])]
            margin = min((f.denominator-f.numerator)*x+f.numerator*y
                         for x,y in zip(whole,other))
            require(margin>=0, 'negative margin', n,h,margin)
            checks += len(bs)
        end=right
    start=F(n-1-end,2*n)
    return (n,end,start,int(start<=PREFIX)),checks


def main():
    data=json.loads((DATA/'schedules.json').read_text())
    require(list(map(int,data))==list(range(50,101)), 'dimensions')
    total=0
    rows=[('n','h','band_start','complete')]
    for key,chain in data.items():
        row,checked=check_dimension(int(key),chain)
        rows.append(row)
        total += checked
    table=''.join(','.join(map(str,row))+'\n' for row in rows)
    path=DATA/'coverage.csv'
    if sys.argv[1:]==['--write-table']:
        path.write_text(table)
    require(table==path.read_text(), 'table mismatch')
    print('Schedules',sum(len(c) for c in data.values()))
    print('Endpoint and link-count inequalities',total)
    print('Complete dimensions in this table',[n for n,h,s,complete in rows[1:] if complete])
    print('First remaining interval',PREFIX,min((s for n,h,s,c in rows[1:] if not c and n==80),default='none'))


if __name__=='__main__':
    main()
