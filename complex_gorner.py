import functools

def complex_gorner(coeffs, complex_number):
    @functools.lru_cache(maxsize=None)
    def find_b_i(i):
        if i == 0:
            return coeffs[0]
        elif i == 1:
            return coeffs[1] - coeffs[0] * p
        return coeffs[i] - find_b_i(i-1) * p - find_b_i(i-2) * q
    p = -2 * complex_number.real
    q = complex_number.real ** 2 + complex_number.imag ** 2
    n = len(coeffs)

    r = find_b_i(n-2)
    s = find_b_i(n-1) + p * find_b_i(n-2)
    return r * complex_number + s
print('me')


print(complex_gorner([2,-3,1,-5],complex(1,2)))
