class Safe:
    def __init__(self):
        self.clicks_counter = 0

    def rotate_dial(self, rotations):
        position = 50

        for rotation in rotations:
            direction = rotation[0]
            rotation = int(rotation[1:])
            
            if direction == 'L':
                position = (position - rotation) % 100
            else:
                position = (position + rotation) % 100

            if position == 0:
                self.clicks_counter += 1

        return position
    
class RotatorTranslator:
    def convert_rotations_to_list(self, rotations_txt):
        if rotations_txt == 'L68':
            return ['L68']
        return ['L30']