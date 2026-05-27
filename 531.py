from math import gcd


class Rational:
    def __init__(self, n=0, d=1):

        if isinstance(n, str):
            parts = n.strip().split('/')

            if len(parts) == 2:
                n = int(parts[0])
                d = int(parts[1])
            else:
                n = int(parts[0])
                d = 1

        if d == 0:
            raise ValueError("Знаменник не може бути 0")

        self.n = n
        self.d = d

        self.reduce()

    def reduce(self):
        g = gcd(self.n, self.d)

        self.n //= g
        self.d //= g

        if self.d < 0:
            self.n *= -1
            self.d *= -1

    def __add__(self, other):

        if isinstance(other, int):
            other = Rational(other)

        return Rational(
            self.n * other.d + other.n * self.d,
            self.d * other.d
        )

    def __sub__(self, other):

        if isinstance(other, int):
            other = Rational(other)

        return Rational(
            self.n * other.d - other.n * self.d,
            self.d * other.d
        )

    def __mul__(self, other):

        if isinstance(other, int):
            other = Rational(other)

        return Rational(
            self.n * other.n,
            self.d * other.d
        )

    def __truediv__(self, other):

        if isinstance(other, int):
            other = Rational(other)

        if other.n == 0:
            raise ZeroDivisionError("Ділення на 0")

        return Rational(
            self.n * other.d,
            self.d * other.n
        )

    def __call__(self):
        return self.n / self.d

    def __getitem__(self, key):

        if key == 'n':
            return self.n

        elif key == 'd':
            return self.d

        else:
            raise KeyError("Ключ має бути 'n' або 'd'")

    def __setitem__(self, key, value):

        if key == 'n':
            self.n = value

        elif key == 'd':

            if value == 0:
                raise ValueError("Знаменник не може бути 0")

            self.d = value

        else:
            raise KeyError("Ключ має бути 'n' або 'd'")

        self.reduce()

    def __str__(self):

        if self.d == 1:
            return str(self.n)

        return f"{self.n}/{self.d}"


def parse_number(token):

    if '/' in token:
        return Rational(token)

    return Rational(int(token))


def evaluate_expression(expr):

    tokens = expr.split()

    result = parse_number(tokens[0])

    i = 1

    while i < len(tokens):

        op = tokens[i]
        num = parse_number(tokens[i + 1])

        if op == '+':
            result = result + num

        elif op == '-':
            result = result - num

        elif op == '*':
            result = result * num

        elif op == '/':
            result = result / num

        i += 2

    return result


with open("input01.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

print("\nРезультати:\n")

for line in lines:

    line = line.strip()

    if line:

        try:
            result = evaluate_expression(line)

            print(f"Вираз: {line}")
            print(f"Результат: {result}")
            print(f"Десятковий вигляд: {result()}")
            print("-" * 40)

        except Exception as e:
            print(f"Помилка у виразі '{line}': {e}")