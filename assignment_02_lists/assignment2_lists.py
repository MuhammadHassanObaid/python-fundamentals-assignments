# Q1: Basic operations
fruits= ["Banana", "Orange", "Grapes", "Mango", "Peach"]

print("First fruit: ", fruits[0])
 print("Last fruit:", fruits[-1])

fruits.append(" Mango")
 fruits.insert(1, "Apple")

print("Final l ist:", fruits)
print("Length: ", len(fruits))


# Q2  Sum and average
marks =  [78, 85, 62, 90, 71]

total =  sum(marks)
average =  total / len(marks)

print(f"Total:  {total}, Average:  {average:.2f}, "
      f"Highest:  {max(marks)}, Lowest:  {min(marks)}")


# Q3: Even and odd split
nums =[12, 7, 33, 40, 18, 5, 21]
 even = []
 odd = []

for num in nums:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print("Even:", even)
 print("Odd:", odd)


# Q4: Manual reverse
numbers= [1, 2, 3, 4, 5]
 reversed_list = []

for i in range(len(numbers) - 1, -1, -1):
    reversed_list.append(numbers[i])

 print("Reversed list:", reversed_list)


# Q5: Remove duplicates
 items =[3, 5, 3, 8, 5, 9, 1, 8]
unique_items = []

for item in items:
    if item not in unique_items:
        unique_items.append(item)

 print(unique_items)


# Q6:   Second largest distinct number
numbers =[45, 12, 89, 67, 89, 23]
 largest =None
second_largest = None

for num in numbers:
    if largest is None or num > largest:
        second_largest = largest
        largest = num
    elif num != largest and (
        second_largest is None or num > second_largest
    ):
        second_largest = num

if second_largest is not None:
    print("Second largest:", second_largest)
else:
    print("No second largest distinct number")


# Q7:  Shopping list
 shopping_list =[]

while True:
    item = input("Enter item (or done): ").strip()

    if item.lower() == "done":
        break

    if item:
        shopping_list.append(item)

for i, item in enumerate(shopping_list, start=1):
    print(f"{i}. {item}")


# Q8: Common elements
a =[1, 2, 3, 4, 5]
b =[4, 5, 6, 7]
common = []

for item in a:
    if item in b:
        common.append(item)

 print(common)


# Q9:  List comprehension
squares =[n ** 2 for n in range(1, 11)]
divisible_by_7= [n for n in range(1, 51) if n % 7 == 0]
names = ["ali", "sara", "ahmed"]
uppercase_names= [name.upper() for name in names]

print("Squares:", squares)
print("Divisible by 7:", divisible_by_7)
print("Uppercase names:", uppercase_names)


# Q10:  Nested list
students =[
    ["Ali", 85],
    ["Sara", 92],
    ["Usman", 78],
    ["Ayesha", 95]
]

total_marks= 0
topper =students[0]

for name, marks in students:
    print(f"{name}: {marks}")
    total_marks += marks

    if marks > topper[1]:
        topper = [name, marks]

average= total_marks / len(students)

print(f"Topper: {topper[0]} ({topper[1]})")
print(f"Class average: {average}")