"""Finite integer checks of both orientations of the midpoint identity."""
from collections import Counter


def check(n, end=8192, width=48):
    # Produce a strict path. Ties at zero may be broken either way.
    R = n
    states = [R]
    digits = []
    for j in range(n+1, end+width+1):
        bit = int(2*R > j)
        R = 2*R-j*bit
        assert 1 <= R <= j
        states.append(R)
        digits.append(bit)
    scale = 1 << width
    data = Counter()
    word = weighted = 0
    for i in range(len(digits)-1, -1, -1):
        # Encode x_k and F(x_k) through width bits, dropping the old last bit.
        word_lo = word & 1
        weighted = ((weighted + word - (width+1)*word_lo) >> 1) + digits[i]*(scale//2)
        word = (word >> 1) + digits[i]*(scale//2)
        k = n+i
        if k > end or k < 16:
            continue
        residual = states[i]
        z = 2*residual-k-2
        # The interval for x_k is strictly between word/scale and (word+1)/scale.
        # Check both this expansion and its complementary continuation from k.
        assert k*word+weighted+states[i+width] == residual*scale
        for sign in [1,-1]:
            w = word if sign == 1 else scale-1-word
            zz = sign*z
            left = w < scale//2
            y0 = (scale//2-1-w) if left else w-scale//2
            if abs(zz)<=1:
                assert k*(y0+1)<=scale
                data[zz]+=1
            else:
                assert k*y0>=scale
            if k%2:
                assert (left and k*(y0+1)<=scale)==(zz==-1)
            data["checked"]+=1
    return data


if __name__ == "__main__":
    total = sum((check(i) for i in range(2,129)), Counter())
    print('PASS midpoint inequalities including complementary tails',total)
