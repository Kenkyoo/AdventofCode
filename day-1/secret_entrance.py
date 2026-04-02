def read_instructions(filename):
    instructions = []
    with open(filename) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            direction = line[0]
            steps = int(line[1:])
            instructions.append((direction, steps))
    return instructions

instructions = read_instructions("input.txt")

def secret_entrance(instructions):
    count = 0
    dial = 50
    for direction, steps in instructions:
        if direction == "R":
            dial = (dial + steps) % 100
            if dial == 0:
                count += 1
        elif direction == "L":
            dial = (dial - steps) % 100
            if dial == 0:
                count += 1
    print(count, dial)
secret_entrance(instructions)