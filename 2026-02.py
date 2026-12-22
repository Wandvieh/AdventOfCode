import re

with open("2026-02.txt", "r") as f:
    program = f.read()

waypoints = "roygbv"

def get_distance(program):
    distance = 0

    # First, check all double visited waypoints

    print("Aktuelles Programm:", program)

    for char in waypoints:
        for result in re.findall(f"{char}{char}+", program):
            distance += (len(result) - 1) * 6
        program = re.sub(f"{char}{char}+", f"{char}", program)

    print("Programm nach Kürzung der Dopplungen:", program)
    print("Gesammelte Distanz:", distance)

    # Now check each char in the program and calculate the distance

    curr_char = "r"

    for new_char in program:
        new_char_index = waypoints.find(new_char)
        curr_char_index = waypoints.find(curr_char)
        # print(f"curr_char: {curr_char} with index {curr_char_index}; new_char: {new_char} with index {new_char_index}")
        if new_char_index > curr_char_index:
            distance += (new_char_index - curr_char_index)
        elif new_char_index < curr_char_index:
            distance += (new_char_index+6 - curr_char_index)
        else: distance += 6
        curr_char = waypoints[new_char_index]

    return distance

# print("Distanz 1:", get_distance(program))

# Part 2

new_program = ""

for char in "rvbgyo":
    new_program = f"{new_program}{f'{char}'*len(re.findall(f'{char}', program))}"
# print(new_program)

print("Distanz 2:", get_distance(new_program))