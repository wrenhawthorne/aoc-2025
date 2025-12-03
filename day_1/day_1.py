class Safe:
    def rotate_dial(self, rotations):
        current_position = 50

        for rotation in rotations:
            direction = rotation[0]
            rotation = int(rotation[1:])
            
            if direction == 'L':
                current_position = (current_position - rotation) % 100
            else:
                current_position += rotation

        return current_position