from tally import total


def test_sums_lines():
    assert total(["1", "2.5", ""]) == 3.5
