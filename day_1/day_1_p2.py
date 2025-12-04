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

    # def parse_rotations(self, rotations: list[str]) -> int:
    #     for rotation in rotations:
    #         direction = rotation[0]
    #         rotation = int(rotation[1:])
    #     if direction == 'L':
    #         rotation = rotation * -1
    #     self.rotate_dial(rotation)

    # def _rotate_dial(self, amount: int) -> int:
    #     print('amt', amount)
    #     self.position = (self.position - amount) % 100
    #     print('pos', self.position, ((self.position + amount) % 100))

    #     if self.position == 0:
    #         self.clicks_counter += 1

    def get_position(self):
        return self.position
    
    def get_clicks(self):
        return self.clicks_counter
    
class RotatorTranslator:
    @staticmethod
    def convert_file_to_rotations(filepath: str) -> list[str]:
        rotations = []

        with open(filepath, 'r') as f:
            rotations_str = f.read()

        rotations = rotations_str.splitlines()
        return rotations
    
def main():
    safe = Safe()
    input_path = 'day_1/input.txt'
    input_list = RotatorTranslator.convert_file_to_rotations(input_path)
    safe.rotate_dial(input_list)
    print(f'The password is {safe.get_clicks()}!')

if __name__=="__main__":
    main()