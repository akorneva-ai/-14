N = int(input())
dictionary = {}

for _ in range(N):
    lines = input().split()
    dictionary[lines[0]] = lines[1:]

last_line = input()

for _ in dictionary:
    if last_line in dictionary[_]:
        last_line = _

print(last_line)