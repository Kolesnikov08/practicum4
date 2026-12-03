file = open("input.txt", "r")
text = file.readlines()
file.close()

file = open("output.txt", "w")
for line in text:
    if line.lower().startswith("a"):
        file.write(line)
file.close()