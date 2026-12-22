# test_unit_testing.py
"""Python Essentials: Unit Testing."""

from contextlib import contextmanager

import unit_testing


class ExcInfo:
    value = None


@contextmanager
def raises(exc_type):
    """Stand-in for pytest.raises: fail unless exc_type is raised; expose it as excinfo.value."""
    info = ExcInfo()
    try:
        yield info
    except exc_type as e:
        info.value = e
    else:
        raise AssertionError(f"{exc_type.__name__} was not raised")


def test_add():
    assert unit_testing.add(1, 3) == 4, "failed on positive integers"
    assert unit_testing.add(-5, -7) == -12, "failed on negative integers"
    assert unit_testing.add(-6, 14) == 8


def test_divide():
    assert unit_testing.divide(4, 2) == 2, "integer division"
    assert unit_testing.divide(5, 4) == 1.25, "float division"
    with raises(ZeroDivisionError) as excinfo:
        unit_testing.divide(4, 0)
    assert excinfo.value.args[0] == "second input cannot be zero"


# Problem 1
def test_smallest_factor():
    assert unit_testing.smallest_factor(1) == 1, "1 is its own factor"
    for p in [2, 3, 5, 7, 11, 13, 97]:
        assert unit_testing.smallest_factor(p) == p, f"prime {p}"
    for n, f in [(6, 2), (15, 3), (35, 5), (91, 7), (1000, 2)]:
        assert unit_testing.smallest_factor(n) == f, f"composite {n}"
    for p in [2, 3, 5, 7, 11]:
        assert unit_testing.smallest_factor(p * p) == p, f"square of prime {p}"


# Problem 2
def test_month_length():
    for m in ["September", "April", "June", "November"]:
        assert unit_testing.month_length(m) == 30
        assert unit_testing.month_length(m, leap_year=True) == 30
    for m in ["January", "March", "May", "July", "August", "October", "December"]:
        assert unit_testing.month_length(m) == 31
        assert unit_testing.month_length(m, leap_year=True) == 31
    assert unit_testing.month_length("February") == 28
    assert unit_testing.month_length("February", leap_year=True) == 29
    assert unit_testing.month_length("Smarch") is None
    assert unit_testing.month_length("february") is None, "month names are case sensitive"


# Problem 3
def test_operate():
    assert unit_testing.operate(4, 2, '+') == 6
    assert unit_testing.operate(4, 2, '-') == 2
    assert unit_testing.operate(4, 2, '*') == 8
    assert unit_testing.operate(4, 2, '/') == 2
    assert unit_testing.operate(5, 4, '/') == 1.25
    assert unit_testing.operate(-3, 7, '-') == -10
    with raises(TypeError) as excinfo:
        unit_testing.operate(4, 2, 3)
    assert excinfo.value.args[0] == "oper must be a string"
    with raises(ZeroDivisionError) as excinfo:
        unit_testing.operate(4, 0, '/')
    assert excinfo.value.args[0] == "division by zero is undefined"
    with raises(ValueError) as excinfo:
        unit_testing.operate(4, 2, '%')
    assert excinfo.value.args[0] == "oper must be one of '+', '/', '-', or '*'"


# Problem 4
def set_up_fractions():
    frac_1_3 = unit_testing.Fraction(1, 3)
    frac_1_2 = unit_testing.Fraction(1, 2)
    frac_n2_3 = unit_testing.Fraction(-2, 3)
    return frac_1_3, frac_1_2, frac_n2_3


def test_fraction_init():
    frac_1_3, frac_1_2, frac_n2_3 = set_up_fractions()
    assert frac_1_3.numer == 1
    assert frac_1_2.denom == 2
    assert frac_n2_3.numer == -2
    frac = unit_testing.Fraction(30, 42)
    assert frac.numer == 5
    assert frac.denom == 7
    with raises(ZeroDivisionError) as excinfo:
        unit_testing.Fraction(1, 0)
    assert excinfo.value.args[0] == "denominator cannot be zero"
    with raises(TypeError) as excinfo:
        unit_testing.Fraction(1.5, 2)
    assert excinfo.value.args[0] == "numerator and denominator must be integers"
    with raises(TypeError) as excinfo:
        unit_testing.Fraction(1, "2")
    assert excinfo.value.args[0] == "numerator and denominator must be integers"


def test_fraction_str():
    frac_1_3, frac_1_2, frac_n2_3 = set_up_fractions()
    assert str(frac_1_3) == "1/3"
    assert str(frac_1_2) == "1/2"
    assert str(frac_n2_3) == "-2/3"
    assert str(unit_testing.Fraction(4, 2)) == "2"
    assert str(unit_testing.Fraction(0, 5)) == "0"


def test_fraction_float():
    frac_1_3, frac_1_2, frac_n2_3 = set_up_fractions()
    assert float(frac_1_3) == 1 / 3.
    assert float(frac_1_2) == .5
    assert float(frac_n2_3) == -2 / 3.
    assert float(unit_testing.Fraction(6, 3)) == 2.0


def test_fraction_eq():
    frac_1_3, frac_1_2, frac_n2_3 = set_up_fractions()
    assert frac_1_2 == unit_testing.Fraction(1, 2)
    assert frac_1_3 == unit_testing.Fraction(2, 6)
    assert frac_n2_3 == unit_testing.Fraction(8, -12)
    assert not frac_1_2 == frac_1_3
    assert frac_1_2 == 0.5
    assert not frac_1_3 == 0.5


def test_fraction_add():
    frac_1_3, frac_1_2, frac_n2_3 = set_up_fractions()
    assert frac_1_3 + frac_1_2 == unit_testing.Fraction(5, 6)
    assert frac_1_3 + unit_testing.Fraction(2, 3) == unit_testing.Fraction(1, 1)
    assert frac_1_3 + frac_n2_3 == unit_testing.Fraction(-1, 3)


def test_fraction_sub():
    frac_1_3, frac_1_2, frac_n2_3 = set_up_fractions()
    assert frac_1_2 - frac_1_3 == unit_testing.Fraction(1, 6)
    assert frac_1_3 - frac_1_3 == 0
    assert frac_1_3 - frac_n2_3 == unit_testing.Fraction(1, 1)


def test_fraction_mul():
    frac_1_3, frac_1_2, frac_n2_3 = set_up_fractions()
    assert frac_1_3 * frac_1_2 == unit_testing.Fraction(1, 6)
    assert frac_1_2 * frac_n2_3 == unit_testing.Fraction(-1, 3)


def test_fraction_truediv():
    frac_1_3, frac_1_2, frac_n2_3 = set_up_fractions()
    assert frac_1_3 / frac_1_2 == unit_testing.Fraction(2, 3)
    assert frac_n2_3 / frac_1_3 == -2
    with raises(ZeroDivisionError) as excinfo:
        frac_1_2 / unit_testing.Fraction(0, 1)
    assert excinfo.value.args[0] == "cannot divide by zero"


# Problem 5
HAND1 = ["1022", "1122", "0100", "2021",
         "0010", "2201", "2111", "0020",
         "1102", "0200", "2110", "1020"]


def test_is_set():
    assert unit_testing.is_set("0000", "1111", "2222"), "all different in every digit"
    assert unit_testing.is_set("1022", "1122", "1222"), "same in three digits, different in one"
    assert unit_testing.is_set("0012", "1120", "2201"), "different in all four digits"
    assert not unit_testing.is_set("1022", "1122", "1020"), "docstring example is not a set"
    assert not unit_testing.is_set("0000", "0000", "0001"), "two same, one different"
    assert not unit_testing.is_set("2100", "2200", "2010")


def test_count_sets():
    assert unit_testing.count_sets(HAND1) == 6
    no_sets = ["0000", "0001", "0010", "0011", "0100", "0101",
               "0110", "0111", "1000", "1001", "1010", "1011"]
    assert unit_testing.count_sets(no_sets) == 0, "only digits 0 and 1 can never sum to a multiple of 3 across three distinct cards"


def test_count_sets_errors():
    cases = [
        (HAND1[:11], "there must be exactly 12 cards"),
        (HAND1 + ["2222"], "there must be exactly 12 cards"),
        (HAND1[:11] + [HAND1[0]], "the cards must all be unique"),
        (HAND1[:11] + ["10222"], "each card must have exactly 4 digits"),
        (HAND1[:11] + ["102"], "each card must have exactly 4 digits"),
        (HAND1[:11] + ["1023"], "each digit must be 0, 1, or 2"),
        (HAND1[:11] + ["10a2"], "each digit must be 0, 1, or 2"),
    ]
    for cards, message in cases:
        with raises(ValueError) as excinfo:
            unit_testing.count_sets(cards)
        assert excinfo.value.args[0] == message, cards
