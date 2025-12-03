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
    
    def get_clicks(self):
        return self.clicks_counter
    
class RotatorTranslator:
    def __init__(self):
        self.rotations = []

    def convert_txt_to_str(self, filepath):
        with open(filepath, "r") as f:
            return f.read()

    def convert_str_to_list(self, rotations_str):
        self.rotations = rotations_str.splitlines()
        return self.rotations