with open("input.txt","r") as file:
    text = file.readlines()
with open("input.txt","w") as file:
    for line in text:
        if int(line) != 100:
            file.write(line)
