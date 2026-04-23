numbers = [10, 25, 67, 3, 89, 45]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
print("Largest number is:", largest)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
even = 0
odd = 0
for num in numbers:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1
print("Even numbers:", even)
print("Odd numbers:", odd)

numbers = [5, 10, 15, 20, 25]
reversed_list = numbers[::-1]
print("Original list:", numbers)
print("Reversed list:", reversed_list)

marks = {"Math": 85,"Science": 90,"English": 78}
total = sum(marks.values())
average = total / len(marks)
