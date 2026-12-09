
def calculate_average(numbers):
    total = sum(numbers)
    count = len(numbers)
    average = total / count
    return average


# Test 1
numbers1 = [10, 20, 30, 40, 50]
print("Average 1:", calculate_average(numbers1))

# Test 2
numbers2 = [5, 15, 25]
print("Average 2:", calculate_average(numbers2))

# Test 3
numbers3 = [80, 90, 100]
print("Average 3:", calculate_average(numbers3))
