"""Integer dynamic programming and exact interval unions for a split facet."""
from fractions import Fraction as F
from math import lcm



def blocks(n, j, limit=5):
    """Intervals in h = n-1-2n q/M. One of the 2^j blocks can vary."""
    c = 1 << j
    top = n-1-j
    D = lcm(*range(1, n+1))
    # Integer multiples of D. The sign of a total is what matters.
    z = [n*(2 + (n-k)%2)*(D//(n-k)) - D*(k+1) for k in range(top+1)]
    # For c-1 whole blocks, keep only the best slack for each total cost.
    prev = [0]
    for _ in range(c-1):
        curr = [None] * min(len(prev) + top, c*limit+1)
        for k, s in enumerate(z):
            for r in range(min(len(prev), len(curr)-k)):
                v = prev[r]+s
                if curr[r+k] is None or curr[r+k] < v:
                    curr[r+k] = v
        prev = curr
    # In the last block give the same cost to the best affine endpoint.
    for total in range(min(c*limit, len(prev)-1+top)):
        # Left and right segments may leave a gap. Emit both separately.
        last, first = None, None
        for k in range(max(0, total-len(prev)+1), min(total+1, top)):
            x = prev[total-k] + z[k]
            y = prev[total-k] + z[k+1]
            if x >= 0:
                last = max(0 if last is None else last, 1 if y >= 0 else F(x,x-y))
            if y >= 0:
                first = min(1 if first is None else first, 0 if x >= 0 else F(-x,y-x))
        if last is not None:
            yield F(total,c), F(total+last,c)
        if first is not None:
            yield F(total+first,c), F(total+1,c)


def reach(n, depth=6):
    end = F(0)
    for lo,hi in sorted(pair for j in range(min(n-2,depth)+1) for pair in blocks(n,j)):
        if lo > end:
            break
        end = max(end,hi)
    return end


def table(bound=F(473,1024), max_n=62, depth=6):
    for n in range(6,max_n+1):
        lower = F(1,4) if n == 6 else F(5,16) if n <= 8 else F(3,8) if n<12 else bound
        h = reach(n, depth)
        upper = F(n-1-h,2*n)
        yield n,lower,h,upper,int(upper<=lower)


if __name__ == '__main__':
    print('n,prefix,h,band_start,complete')
    for row in table():
        print(*row,sep=',')
