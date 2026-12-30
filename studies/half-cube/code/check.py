"""Reproduce the two interval proofs, without a linear programming package."""
import csv
from fractions import Fraction as F
from projections import check, DATA, boundary, verify
from tiles import table
from obstruction import bounds


def main():
    end = verify()
    check(end == F(473,1024), 'end')
    # The first two records are also valid below n=12.
    for n in range(7,12):
        check(F(boundary(4,11),16*n) <= F(1,4), n)
        check(F(boundary(3,5),8*n) <= F(5,16), n)
    print('projections verified')
    with open(DATA/'tiles.csv') as src:
        it = csv.reader(src)
        check(next(it) == ['n','prefix','h','band_start','complete'], 'header')
        certs = list(it)
    rows = list(table(end))
    check([[str(t) for t in r] for r in rows] == certs, 'block table')
    done = [n for n,lo,h,hi,ok in rows if ok]
    check(done == list(range(6,50))+[51,53,55,57,59], 'range')
    print('block intervals verified', done)
    for L,d in [(8,10),(55,203)]:
        check(bounds(L,d)[3] > 0, 'obstruction')
    print('obstructions verified')


if __name__ == '__main__':
    main()
