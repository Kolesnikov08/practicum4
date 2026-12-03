with open("input.txt", "r") as file:
    text = file.readlines()
with open("output.txt","w") as file:
    c = 1
    for line in text:
        if c % 2 == 0:
            file.write(str(line))
        c += 1