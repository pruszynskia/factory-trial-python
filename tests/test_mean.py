from tally import mean


def test_ac1_mean_of_two_numbers():
    assert mean(["1", "3"]) == 2.0


def test_ac2_mean_of_empty_is_zero():
    assert mean([]) == 0.0


def test_ac3_blank_lines_are_ignored():
    assert mean(["1", "", "  ", "3"]) == 2.0
    assert mean(["", " "]) == 0.0
