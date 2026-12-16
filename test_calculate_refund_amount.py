from app.rules import HELPERS


def _f():
    assert 'calculate_refund_amount' in HELPERS, 'helper calculate_refund_amount is not registered'
    return HELPERS['calculate_refund_amount']['fn']


def test_calculate_refund_amount_example_0():
    assert _f()(**{'requested_cents': 1500}) == 1500

def test_calculate_refund_amount_example_1():
    assert _f()(**{'requested_cents': 500}) == 500

def test_calculate_refund_amount_example_2():
    assert _f()(**{'requested_cents': 0}) == 0


# --- examiner's edge cases ---
def test_refund_zero():
    assert calculate_refund_amount(0) == 0


def test_refund_one_cent():
    assert calculate_refund_amount(1) == 1


def test_refund_small_amount():
    assert calculate_refund_amount(5) == 5


def test_refund_example_500():
    assert calculate_refund_amount(500) == 500


def test_refund_example_1500():
    assert calculate_refund_amount(1500) == 1500


def test_refund_large_amount():
    # a value well beyond typical ticket amounts
    assert calculate_refund_amount(999_999_999) == 999_999_999


def test_refund_negative_amount():
    # No rule forbids negatives; the function should echo the request
    assert calculate_refund_amount(-100) == -100
