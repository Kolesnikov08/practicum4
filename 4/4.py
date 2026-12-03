file = open("input.txt","r")
text = file.readlines()
file.close()

file = open("output.txt","w")
for line in text:
        if len(line.strip()) > 20:
            text1 = line
            file.write(text1)
file.close()