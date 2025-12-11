"""
The function has to get and input in "float" and it has to use this formula a² + b² = c²
"""
def hypotenuse(a: float, b: float) -> float:
    c = (a ** 2 + b ** 2) ** 0.5

    return c


def main():
    print("Hypotenuse Calculator")

    a = float(input("Enter the first side: "))
    b = float(input("Enter the second side: "))

    c = hypotenuse(a, b)

    print("The hypotenuse is:", c)

main()
