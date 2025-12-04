class Safe:
    def __init__(self):
        self.clicks_counter = 0
        self.position = 50

    def parse_rotations(self, rotations: list[str]) -> int:
        for rotation in rotations:
            direction = rotation[0]
            rotation = int(rotation[1:])
            self.rotate_dial(direction, rotation)

    def rotate_dial(self, direction, amount):
        if direction == 'L':
            self.position = (self.position - amount) % 100
        else:
            self.position = (self.position + amount) % 100

        if self.position == 0:
            self.clicks_counter += 1

        return self.position
    
    def get_clicks(self):
        return self.clicks_counter
    
class RotatorTranslator:
    @staticmethod
    def convert_str_to_list(rotations_str: str) -> list[str]:
        rotations = []

        rotations = rotations_str.splitlines()
        return rotations
    
def main():
    safe = Safe()

    with open('day_1/input.txt', 'r') as f:
        rotations_str = f.read()

    input_list = RotatorTranslator.convert_str_to_list(rotations_str)
    safe.parse_rotations(input_list)
    print(f'The password is {safe.get_clicks()}!')

if __name__=="__main__":
    main()