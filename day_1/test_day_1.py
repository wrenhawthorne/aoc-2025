from day_1 import rotate_dial

class TestRotateDial:
    def test_left_turn_decrements_position(self):
        input = ['L1']
        output = rotate_dial(input)
        expected = 49
        assert output == expected

        input = ['L20']
        output = rotate_dial(input)
        expected = 30
        assert output == expected

    def test_right_turn_increments_position(self):
        input = ['R1']
        output = rotate_dial(input)
        expected = 51
        assert output == expected

        input = ['R20']
        output = rotate_dial(input)
        expected = 70
        assert output == expected

    def test_multiple_left_turns(self):
        input = ['L1', 'L2', 'L3']
        output = rotate_dial(input)
        expected = 44
        assert output == expected

    def test_multiple_right_turns(self):
        input = ['R1', 'R2', 'R3']
        output = rotate_dial(input)
        expected = 56
        assert output == expected