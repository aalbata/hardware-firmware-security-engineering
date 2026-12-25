from models import lab01


def test_first():
    # Independent oracle: every optional guard doubles the accepted set.
    for mask in range(8):
        result = lab01(mask)
        assert result["summary"] == 2**(3-mask.bit_count()) - 1
        assert result["rows"][7][-2:] == [1, 0]
        assert all(r[5] == int((r[0] & mask) == mask) for r in result["rows"])
    assert lab01(3)["details"]["threshold_after_case_3"] == 4
    assert lab01(7)["details"]["threshold_after_case_3"] == 8
