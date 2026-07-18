from skillproof.stats import significant_above_half, wilson_interval


def test_wilson_zero_n():
    assert wilson_interval(0, 0) == (0.0, 1.0)


def test_wilson_bounds():
    lo, hi = wilson_interval(8, 10)
    assert 0 <= lo < 0.8 < hi <= 1


def test_significance_requires_margin():
    # 3/5 wins is not significant; 19/20 is
    assert not significant_above_half(3, 5)
    assert significant_above_half(19, 20)


def test_coin_flip_not_significant():
    assert not significant_above_half(10, 20)
