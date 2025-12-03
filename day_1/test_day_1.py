from day_1 import rotate_dial

class TestRotateDial:
    def test_left_turn_decrements_position(self):
        input = 'L1'
        output = rotate_dial(input)
        expected = 49
        assert output == expected

        input = 'L20'
        output = rotate_dial(input)
        expected = 30
        assert output == expected