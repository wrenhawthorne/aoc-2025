class TestRotateDial:
    def test_single_left_turn_decrements_position(self):
        assert rotate_dial('L1') == 49