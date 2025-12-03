class Safe:
    def rotate_dial(self, rotations):
        position = 50

        for rotation in rotations:
            direction = rotation[0]
            rotation = int(rotation[1:])
            
            if direction == 'L':
                position = (position - rotation) % 100
            else:
                position = (position + rotation) % 100

        return position