from collections import defaultdict
from dataclasses import dataclass, field


@dataclass
class Curve:
    a: int
    b: int
    p: int


@dataclass
class Point:
    x: int
    y: int
    curve: Curve
    is_zero_: bool = field(default=False)

    def is_zero(self):
        return self.is_zero_

    @classmethod
    def zero(cls, curve: Curve):
        return cls(0, 0, curve, is_zero_=True)

    def __add__(self, other: Point):
        if other.is_zero():
            return self
        if self.is_zero():
            return other
        other: Point = other

        if self.curve != other.curve:
            raise ValueError("Different curves")

        p = self.curve.p
        if self.x == other.x and self.y == other.y:
            if self.y == 0:
                return Point.zero(self.curve)
            k = ((3 * pow(self.x, 2, p) + self.curve.a) * pow(2 * self.y, -1, p)) % p
            x3 = (pow(k, 2, p) - 2 * self.x) % p
            y3 = (k * (self.x - x3) - self.y) % p
            return Point(x3, y3, self.curve)
        elif self.x != other.x:
            k = ((other.y - self.y) * pow(other.x - self.x, -1, p)) % p
            x3 = (pow(k, 2, p) - self.x - other.x) % p
            y3 = (k * (self.x - x3) - self.y) % p
            return Point(x3, y3, self.curve)
        else:
            return Point.zero(self.curve)

    def __mul__(self, m: int) -> Point:
        acc = self
        result = Point.zero(self.curve)
        while m > 0:
            if m % 2 == 1:
                result = acc + result
            acc = acc + acc
            m //= 2
        return result


def find_points(curve: Curve) -> list[Point]:
    points = [Point.zero(curve)]
    ys: defaultdict[int, list[int]] = defaultdict(list)
    for y in range(curve.p):
        square = pow(y, 2, curve.p)
        ys[square].append(y)
    for x in range(curve.p):
        square = (pow(x, 3, curve.p) + curve.a * x + curve.b) % curve.p
        for y in ys[square]:
            points.append(Point(x, y, curve))
    return points


def main(a, b, p):
    curve = Curve(a, b, p)
    points = find_points(curve)
    print("\n".join(map(str, points)))
    print()

    s = f"   +   | " + ' '.join(map(lambda p: str((p.x, p.y)), points))
    print(s)
    print('-' * len(s))

    for i in points:
        print((i.x, i.y), end=' | ')
        print(' '.join(map(lambda p: str((p.x, p.y)), map(lambda p: i + p, points))))


if __name__ == '__main__':
    main(1, 3, 7)
