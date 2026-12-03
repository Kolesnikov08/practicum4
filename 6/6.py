try:
    with open("input.txt","r") as file:
        text = file.readlines()
    a = int(text[0])
    with open("output.txt","w") as file:
        if a == len(text) - 1:
            file.write("YES")
        else:
            file.write("NO")
except ValueError:
    with open("output.txt","w") as file:
        file.write("ERROR")