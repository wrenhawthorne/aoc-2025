import pytest
from day_1_p2 import Safe

class TestParseRotations:
    @pytest.mark.parametrize("test_input,expected", [
        (['L1'], 0), 
        (['L20'], 0),
        (['L50'], 1),
        (['R50'], 1),
        ])
    def test_landing_on_zero_increases_clicks(self, test_input, expected):
        safe = Safe()
        safe.rotate_dial(test_input)
        assert safe.get_clicks() == expected

    @pytest.mark.parametrize("test_input,expected", [
        (['L51'], 1), 
        ])
    def test_passing_zero_increases_clicks(self, test_input, expected):
        safe = Safe()
        safe.rotate_dial(test_input)
        assert safe.get_clicks() == expected