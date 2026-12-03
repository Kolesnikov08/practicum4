with open("input.txt","r") as file:
    text = file.readlines()
cp = []
for line in text:
    line = int(line)
    cp.append(line)
months = []
days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
sta = 0
for day in days:
    st = sum(cp[sta:sta + day]) / day
    months.append(st)
    sta += day
with open("output.txt","w") as file:
    for month in months:
        file.write(str(month) + "\n")