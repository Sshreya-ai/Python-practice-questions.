# Question 1
Write a function that checks whether a number is positive, negative, or zero.

num = int(input("Enter the number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")
# Question 2
Write a program to reverse a string using a loop.
text = input("Enter a string: ")
rev = ""

for i in text:
    rev = i + rev

print("Reversed string:", rev)
# Question 3
Write a program to find the largest number in a list without using max().

lst = [4, 9, 2, 15, 6]

largest = lst[0]

for i in lst:
    if i > largest:
        largest = i

print("Largest number:", largest)
# Question 4
Write a function to calculate factorial of a number using a loop.

num = int(input("Enter a number: "))
fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial:", fact)
# Question 5
Write a program to count how many times a given number appears in a list.

lst = [1, 2, 3, 2, 4, 2, 5]
num = int(input("Enter number to count: "))

count = 0

for i in lst:
    if i == num:
        count += 1

print("Count:", count)
# Question 6
Write a program to separate even and odd numbers from a list.

lst = [1, 2, 3, 4, 5, 6, 7, 8]

even = []
odd = []

for i in lst:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Even:", even)
print("Odd:", odd)
# Question 7
Write a program to print all keys and values of a dictionary.

data = {"a": 1, "b": 2, "c": 3, "d": 4}

for key, value in data.items():
    print(key, ":", value)
# Question 8
Write a function that returns only unique values from a list.

def unique_values(lst):
    unique = []

    for i in lst:
        if i not in unique:
            unique.append(i)

    return unique

print(unique_values([1, 2, 2, 3, 4, 4, 5]))
# Question 9
Write a program to remove duplicate values from a list using a set.

lst = [1, 2, 2, 3, 4, 4, 5]

lst = list(set(lst))

print("Without duplicates:", lst)
# Question 10
Write a program to find the sum of all values in a dictionary.
data = {"a": 10, "b": 20, "c": 30}

total = 0

for value in data.values():
    total += value

print("Sum:", total)
