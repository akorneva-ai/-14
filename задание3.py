N = int(input())
dictionary = {}

for _ in range(N):
    lines = input().split()
    dictionary[lines[0]] = lines[1]

last_line = input()

if last_line in dictionary:
    last_line = dictionary[last_line]

print(last_line)