class Safe:
    def __init__(self):
        self.clicks_counter = 0
        self.position = 50

    def rotate_dial(self, rotations):
        for rotation in rotations:
            direction = rotation[0]
            rotation = int(rotation[1:])
            
            if direction == 'L':
                self.position = (self.position - rotation) % 100
            else:
                self.position = (self.position + rotation) % 100

            if self.position == 0:
                self.clicks_counter += 1

        return self.position
    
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
    
def main():
    converter = RotatorTranslator()
    safe = Safe()

    input_str = converter.convert_txt_to_str('day_1/input.txt')
    input_list = converter.convert_str_to_list(input_str)
    safe.rotate_dial(input_list)
    print(safe.get_clicks())

if __name__=="__main__":
    main()