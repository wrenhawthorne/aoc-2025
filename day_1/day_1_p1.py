class Safe:
    def __init__(self):
        self.clicks_counter = 0
        self.position = 50

    def rotate_dial(self, rotations: list[str]) -> int:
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
    @staticmethod
    def parse_instructions(filepath: str) -> list[str]:
        rotations = []

        with open(filepath, 'r') as f:
            rotations_str = f.read()

        rotations = rotations_str.splitlines()
        return rotations
    
def main():
    safe = Safe()
    input_list = RotatorTranslator.parse_instructions('day_1/input.txt')
    safe.rotate_dial(input_list)
    print(f'The password is {safe.get_clicks()}!')

if __name__=="__main__":
    main()