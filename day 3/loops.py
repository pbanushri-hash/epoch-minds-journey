# For Loop

for i in range(1, 6):
    print(i)# While Loop

i = 1

while i <= 5:
    print(i)
    i = i + 1# Range Function

print("Example 1")
for i in range(5):
    print(i)

print("Example 2")
for i in range(2, 8):
    print(i)

print("Example 3")
for i in range(1, 10, 2):
    print(i)# Break Statement

for i in range(1, 6):
    if i == 3:
        break
    print(i)# Continue Statement

for i in range(1, 6):
    if i == 3:
        continue
    print(i)