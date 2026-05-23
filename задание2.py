N = int(input())
dictionary = {}

for _ in range(N):
    lines = input().split()
    dictionary[lines[0]] = lines[1]

last_line = input().split()

for _ in range(len(last_line)):
    if last_line[_] in dictionary:
        last_line[_] = dictionary[last_line[_]]

print(" ".join(last_line))