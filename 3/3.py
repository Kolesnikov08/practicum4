file = open("input.txt","r")
text = file.readlines()
file.close()

file = open("output.txt","w")
for line in text:
    if line.strip():
        text1 = line[0]
        file.write(text1)
file.close()