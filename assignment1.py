import re

file_name = "regex_sum_2465187.txt"; 

try:
    with open(file_name, "r") as file:
        total_sum = 0

        for line in file:
            numbers = re.findall("[0-9]+", line)

            for number in numbers:
                total_sum += int(number)

        print(f"Total sum: {total_sum}")

except FileNotFoundError:
    print("Can't find the file")