import pytest
from day_1_p2 import Safe

class TestParseRotations:
    @pytest.mark.parametrize("test_input,expected", [
        (['L1'], 0), 
        (['L20'], 0),
        (['L50'], 1),
        (['R50', 'L50', 'L50'], 2)
        ])
    def test_landing_on_zero_increases_clicks(self, test_input, expected):
        safe = Safe()
        safe.parse_rotations(test_input)
        assert safe.get_clicks() == expected