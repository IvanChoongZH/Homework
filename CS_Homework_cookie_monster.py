data = {}
with open("monsters_simple.txt", "r") as f:
    for line in f:
        name, info = line.strip().split(",", 1)
        data[name.strip()] = info.strip()

monster = input("Enter the name of the monster:")
x = data.get(monster)
print(x)