def rotate_dial(rotation):
    starting_value = 50

    if rotation[0] == 'L':
        return starting_value - int(rotation[1:])
    return starting_value + int(rotation[1:])