import os

with open("../input3.txt", "r") as file:
    input = file.read().split("\n")

lines = len(input)
columns = len(input[0])
grid = [[0 for x in range(columns)] for y in range(lines)]
answer = 0

for line in range(lines):
    grid[line] = list(input[line])

for line in range(lines):
    for col in range(columns):
        for size in range(1, lines - max(line,col)):
            if (
                grid[line][col] == '#' and
                grid[line + size][col] == '#' and 
                grid[line + size][col + size] == '#' and
                grid[line][col + size] == '#'
            ):
                answer += 1
                
print(answer)