with open("input.txt", "r") as file:
    text = file.readlines()
seg = text[0].strip().split(".")
seg_day = int(seg[0])
seg_month = int(seg[1])
days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
por = sum(days[:seg_month - 1])
por += seg_day
n = int(text[1])
actual_n = len(text) - 2
if n == actual_n:
    with open("output.txt", "w") as file:
        for line in text[2:]:
            parts = line.split()
            cell = int(parts[0])
            date = parts[1].split(".")
            date_day = int(date[0])
            date_month = int(date[1])
            por1 = sum(days[:date_month - 1])4
            por1 += date_day
            stor_day = por - por1
            if stor_day > 3:
                file.write(str(cell) + "\n")
else:
    with open("output.txt", "w") as file:
        file.write("ERROR")