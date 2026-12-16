# List - stores multiple values and allows duplicates
students = ["Anu", "Ravi", "Anu"]
print("List:", students)

# Dictionary - stores key-value pairs
student = {"name": "Anu", "age": 19}
print("Dictionary:", student)

# Set - stores only unique values
unique_students = {"Anu", "Ravi", "Anu"}
print("Set:", unique_students)

# Tuple - ordered and cannot be changed
subjects = ("Python", "Java", "C")
print("Tuple:", subjects)
# Problem 1: Remove duplicates from a list using a set
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = list(set(numbers))
print("Unique numbers:", unique_numbers)
# Time cost: Fast for removing duplicates.


# Problem 2: Count word frequency using a dictionary
words = ["apple", "banana", "apple", "orange", "banana", "apple"]
frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print("Word frequency:", frequency)
# Time cost: Fast for counting repeated words.


# Problem 3: Check available subjects using a tuple
subjects = ("Python", "Java", "C")
search_subject = "Python"

if search_subject in subjects:
    print(search_subject, "is available")
else:
    print(search_subject, "is not available")
# Time cost: Simple search through a small collection.
