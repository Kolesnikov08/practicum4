try:
    file = open("input.txt", "r")
    num = file.readlines()
    file.close()

    a = int(num[0])
    b = int(num[1])
    c = int(num[2])

    file = open("output.txt","w")
    text = str(a/b+c)
    file.write(text)
    file.close()
except ValueError:
    with open("output.txt","w") as file:
        file.write("data error")
except ZeroDivisionError:
     with open("output.txt","w") as file:
        file.write("division by zero")

