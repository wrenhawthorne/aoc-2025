class Safe:
    def rotate_dial(self, rotations):
        current_position = 50

        for rotation in rotations:
            if rotation[0] == 'L':
                current_position -= int(rotation[1:])
            else:
                current_position += int(rotation[1:])

        return current_position