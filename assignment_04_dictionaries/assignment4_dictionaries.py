# Q1  Student profile

student = {
    "name": "Muhammad Ali",
    "age": 22,
    "city": "Lahore",
    "course": "Software Engineering"
}

# Print each value
for key,value in student.items():
    print(f"{key}: {value}")

# Update city
student["city"] = "Islamabad"

# Add new key
student["batch"] = "2026"

print("Updated profile: ", student)


# Q2:   Safe access

person = {
    "name": "Ali",
    "age": 22
}

email = person.get("email", "Not available")

print("Email: ", email)


#   Q3: Loop through items

prices = {
    "apple": 250,
    "banana": 120,
    "mango": 300
}

for fruit,price in prices.items():
    print(f"{fruit}: Rs. {price}")


# Q4: Total bill

prices = {
    "apple": 250,
    "banana": 120,
    "mango": 300
}

cart = {
    "apple": 2,
    "mango": 3
}

total= 0

for item,quantity in cart.items():
    if item in prices:
        total += prices[item] * quantity
    else:
        print(f"{item} is not available")

print(f"Total: Rs.  {total}")


# Q5: Word frequency

sentence = input("Enter a sentence: ").lower()

words = sentence.split()
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print(frequency)


# Q6:   Phone book

phone_book = {}

while True:
    print("\n===== PHONE BOOK =====")
    print("1.  Add contact")
    print("2. Search contact")
    print("3. Delete contact")
    print("4.  Show all contacts")
    print("5. Exit")

    choice = input("Enter  your choice: ")

    if choice == "1":
        name = input("Enter contact name: ").strip().title()

        if not name:
            print("Name cannot be empty")
            continue

        if name in phone_book:
            print("Contact already exists")
        else:
            number = input("Enter phone number: ").strip()
            phone_book[name] = number
            print("Contact added successfully")

    elif choice == "2":
        name = input("Enter  name to search: ").strip().title()

        if name in phone_book:
            print(f"{name}: {phone_book[name]}")
        else:
            print("Contact not  found")

    elif choice == "3":
        name = input("Enter name  to delete: ").strip().title()

        if name in phone_book:
            del phone_book[name]
            print("Contact  deleted successfully")
        else:
            print("Contact notfound")

    elif choice == "4":
        if not phone_book:
            print("Phone  book is empty")
        else:
            print("\nAll Contacts:")
            for name, number in phone_book.items():
                print(f"{name}:  {number}")

    elif choice == "5":
        print("Exiting phone book...")
        break

    else:
        print("Invalid choice.  Please try again.")


# Q7: Invert a dictionary

codes = {
    "PK": "Pakistan",
    "SA": "Saudi Arabia",
    "AE": "UAE"
}

inverted_codes ={}

for key, value in codes.items():
    inverted_codes[value] = key

print(inverted_codes)


# Q8: Merge   marks

term1 = {
    "Math": 80,
    "English": 70
}

term2 = {
    "Math": 90,
    "Science": 85
}

merged_marks = term1.copy()

for subject,marks in term2.items():

    if subject in merged_marks:
        merged_marks[subject] += marks
    else:
        merged_marks[subject] = marks

print(merged_marks)


# Q9: Nested  dictionary

students = {
    "Ali": {
        "Math": 85,
        "English": 78,
        "Science": 92
    },

    "Sara": {
        "Math": 95,
        "English": 88,
        "Science": 90
    },

    "Usman": {
        "Math": 55,
        "English": 70,
        "Science": 65
    }
}

highest_average =-1
topper= ""

print("===== STUDENT RESULTS =====")

for name,subjects in students.items():

    total = sum(subjects.values())
    average = total / len(subjects)

    print(f"{name}: Average= {average:.2f}")

    if average > highest_average:
        highest_average = average
        topper = name

    # Check if student scored below 60 in any subject
    for subject,marks in subjects.items():

        if marks < 60:
            print(f"Below 60: {name} - {subject}: {marks}")

print(f"\nTopper: {topper} ({highest_average:.2f})")