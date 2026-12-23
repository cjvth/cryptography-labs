def make_group(p: int):
    group = [[0 for _ in range(p - 1)] for _ in range(p - 1)]
    for i in range(1, p):
        for j in range(i, p):
            x = (i * j) % p
            group[i - 1][j - 1] = x
            group[j - 1][i - 1] = x
    return group


def main(p: int):
    pad = 2 + len(str(p))
    group = make_group(p)
    s = f" {'*':<{pad}}|" + ''.join(map(lambda x: f'{x:<{pad}}', range(1, p)))
    print(s)
    print('-' * len(s))
    for i in range(1, p):
        print(f" {i:<{pad}}|" + ''.join(map(lambda x: f'{x:<{pad}}', group[i - 1])))


if __name__ == '__main__':
    main(7)
