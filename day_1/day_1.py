class Safe:
    def __init__(self):
        self.clicks_counter = 0
        
    def rotate_dial(self, rotations):
        position = 50

        for rotation in rotations:
            direction = rotation[0]
            rotation = int(rotation[1:])
            
            if direction == 'L':
                if position - rotation < 0:
                    self.clicks_counter += 1
                position = (position - rotation) % 100
            else:
                position = (position + rotation) % 100

        return position