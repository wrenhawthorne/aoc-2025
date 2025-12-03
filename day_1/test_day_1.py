from day_1 import Safe

class TestRotateDial:
    def test_left_turn_decrements_position(self):
        safe = Safe()
        input = ['L1']
        output = safe.rotate_dial(input)
        expected = 49
        assert output == expected

        input = ['L20']
        output = safe.rotate_dial(input)
        expected = 30
        assert output == expected

    def test_right_turn_increments_position(self):
        safe = Safe()
        input = ['R1']
        output = safe.rotate_dial(input)
        expected = 51
        assert output == expected

        input = ['R20']
        output = safe.rotate_dial(input)
        expected = 70
        assert output == expected

    def test_multiple_left_turns(self):
        safe = Safe()
        input = ['L1', 'L2', 'L3']
        output = safe.rotate_dial(input)
        expected = 44
        assert output == expected

    def test_multiple_right_turns(self):
        safe = Safe()
        input = ['R1', 'R2', 'R3']
        output = safe.rotate_dial(input)
        expected = 56
        assert output == expected

    def test_combination_of_turns(self):
        safe = Safe()
        input = ['L10', 'R5', 'R20', 'L5']
        output = safe.rotate_dial(input)
        expected = 60
        assert output == expected

    def test_rotations_beyond_zero_loop_to_99(self):
        safe = Safe()
        input = ['L51']
        output = safe.rotate_dial(input)
        expected = 99
        assert output == expected

    def test_rotations_beyond_99_loop_to_zero(self):
        safe = Safe()
        input = ['R51']
        output = safe.rotate_dial(input)
        expected = 1
        assert output == expected

    def test_add_click_when_moving_below_zero(self):
        safe = Safe()
        input = ['L51']
        safe.rotate_dial(input)
        output = safe.clicks_counter
        expected = 1
        assert output == expected