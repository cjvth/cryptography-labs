import dataclasses
from dataclasses import dataclass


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
    is_zero_: bool = dataclasses.field(default=False)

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


def main():
    curve = Curve(1, 3, 7)
    print(Point(4, 1, curve) + Point(6, 6, curve))
    print(Point(6, 6, curve) + Point(6, 1, curve))
    print(Point(4, 6, curve) + Point(4, 6, curve))
    print(Point.zero(curve) + Point.zero(curve))
    print(Point.zero(curve) + Point(5, 0, curve))
    print(Point(5, 0, curve) + Point(5, 0, curve))


if __name__ == '__main__':
    main()
