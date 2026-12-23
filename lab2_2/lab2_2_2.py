def fast_pow(x: int, y: int, p: int) -> int:
    result = 1
    while y > 0:
        if y % 2 == 1:
            result = (result * x) % p
        x = (x * x) % p
        y //= 2
    return result


def make_powers(p: int):
    powers = [[0 for _ in range(p - 1)] for _ in range(p - 1)]
    for i in range(1, p):
        for j in range(1, p):
            x = pow(i, j, p)
            powers[i - 1][j - 1] = x
    return powers


def main(p: int):
    pad = 2 + len(str(p))
    powers = make_powers(p)
    s = f" {'*':<{pad}}|" + ''.join(map(lambda x: f'a^{x:<{pad}}', range(1, p)))
    print(s, '|')
    print('-' * len(s), '|')
    for i in range(1, p):
        order = len(set(powers[i - 1]))
        print(f" {i:<{pad}}|" + ''.join(map(lambda x: f'  {x:<{pad}}', powers[i - 1][:order])) + ' ' * ((2 + pad) * (p - order - 1)), '|', order)


if __name__ == '__main__':
    main(7)
