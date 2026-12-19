def find_duplicates(commands):
    duplicates = []

    for command in commands:
        if commands.count(command) > 1 and command not in duplicates:
            duplicates.append(command)

    return duplicates

commands = input("Enter commands separated by spaces: ").split()

print("Repeated commands:", find_duplicates(commands))
