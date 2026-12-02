
frequencies: dict[int, int] = {}

with open("input.txt") as file:
    for num in [int(line.strip()) for line in file]:
        if num in frequencies:
            frequencies[num] += 1
        else:
            frequencies[num] = 1
            
top_three = sorted(frequencies.keys(), reverse=False, key=lambda cur_num: frequencies[cur_num])[:3]
print(top_three[0] * top_three[1] * top_three[2])