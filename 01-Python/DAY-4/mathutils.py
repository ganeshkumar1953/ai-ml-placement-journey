"""mathutils: a small helper module used to demo imports."""

PI_APPROX = 3.14159


def square(n: int) -> int:
    return n * n


def _internal_helper() -> str:
    # leading underscore = "private by convention", not enforced
    return "internal helper"


if __name__ == "__main__":
    # runs ONLY when this file is executed directly, not when imported
    print("mathutils ran directly. square(5) =", square(5))
