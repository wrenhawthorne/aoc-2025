import pytest
from day_1 import Safe, RotatorTranslator

class TestRotateDial:
    def test_left_turn_decrements_position(self):
        safe = Safe()
        input = ['L1']
        expected = 49
        assert safe.rotate_dial(input) == expected

        safe = Safe()
        input = ['L20']
        expected = 30
        assert safe.rotate_dial(input) == expected

    def test_right_turn_increments_position(self):
        safe = Safe()
        input = ['R1']
        expected = 51
        assert safe.rotate_dial(input) == expected

        safe = Safe()
        input = ['R20']
        expected = 70
        assert safe.rotate_dial(input) == expected

    def test_multiple_left_turns(self):
        safe = Safe()
        input = ['L1', 'L2', 'L3']
        expected = 44
        assert safe.rotate_dial(input) == expected

    def test_multiple_right_turns(self):
        safe = Safe()
        input = ['R1', 'R2', 'R3']
        expected = 56
        assert safe.rotate_dial(input) == expected

    def test_combination_of_turns(self):
        safe = Safe()
        input = ['L10', 'R5', 'R20', 'L5']
        expected = 60
        assert safe.rotate_dial(input) == expected

    def test_rotations_beyond_zero_loop_to_99(self):
        safe = Safe()
        input = ['L51']
        expected = 99
        assert safe.rotate_dial(input) == expected

    def test_rotations_beyond_99_loop_to_zero(self):
        safe = Safe()
        input = ['R51']
        expected = 1
        assert safe.rotate_dial(input) == expected

    @pytest.mark.parametrize("test_input,expected", [(['L50'], 1), (['R50'], 1), (['L50', 'R1', 'L1', 'L100'], 3)])
    def test_add_click_when_position_is_zero(self, test_input, expected):
        safe = Safe()
        safe.rotate_dial(test_input)
        assert safe.get_clicks() == expected

class TestTransformInput:
    @pytest.mark.parametrize("test_input,expected", [
            ('L68', ['L68']), 
            ('L30', ['L30']), 
            ('L68\nL30', ['L68', 'L30'])
            ])
    def test_converts_rotations_str_into_list(self, test_input, expected):
        converter = RotatorTranslator()
        assert converter.convert_str_to_list(test_input) == expected

    def test_converts_rotations_txt_into_str(self):
        test_filepath = 'day_1/test_input.txt'
        converter = RotatorTranslator()
        test_str = 'L68\nL30\nR48\nL5\nR60'
        assert converter.convert_txt_to_str(test_filepath) == test_str