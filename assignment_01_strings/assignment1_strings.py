# Q1: Full  name formatter
first = input("Enter first name: ")
last= input("Enter last name: ")
 print(f"Full Name: {first.strip().title()} {last.strip().title()}")


# Q2 Character  counter
sentence= input("Enter a sentence: ")
 total = len(sentence)
without_spaces = len(sentence.replace(" ", ""))
 print(f"Total: {total}, Without spaces: {without_spaces}")


#  Q3: Slicing  practice
text= "Saylani Mass IT Training"
 print("First 7  characters:", text[:7])
print("Last 8 characters:", text[-8:])
print("Reversed:", text[::-1])


# Q4:  Vowel counter
word = input("Enter a word: ")
 count= 0

for ch in word.lower():
    if ch in "aeiou":
        count += 1

print(f"Vowels: {count}")


# Q5   Palindrome check 
 word = input("Enter a word: ")
lower_word = word.lower()

if lower_word == lower_word[::-1]:
    print(f"{word} is a palindrome")
else:
    print(f"{word} is not a palindrome")


# Q6: Word counter
sentence = input("Enter a sentence : ")
 words = sentence.split()
longest = ""

for word in words:
    if len(word) > len(longest):
        longest = word

print(f"Words: {len(words)}, Longest: {longest}")


# Q7  Replace and  clean
msg = " I love Java. Java  is great! "
 msg = msg.strip().replace("Java", "Python")
print(msg)


# Q8  Email username
email = input("Enter an email : ")
 at_index = email.find("@")

if at_index == -1:
    print("Invalid email: missing @")
else:
    username = email[:at_index]
    domain = email[at_index + 1:]
    print(f"Username: {username}, Domain: {domain}")


# Q9 :   Password strength
password = input("Enter a password: ")
 has_upper = False
has_lower = False
 has_digit = False

for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.islower():
        has_lower = True
    elif ch.isdigit():
        has_digit = True

reasons = []

if len(password) < 8:
    reasons.append("less than 8 characters")
if not has_upper:
    reasons.append("no uppercase letter")
if not has_lower:
    reasons.append("no lowercase letter")
if not has_digit:
    reasons.append("no digit")

if not reasons:
    print("Strong")
else:
    print("Weak: " + ", ".join(reasons))


# Q10:   Character frequency
word = input("Enter a word: ")
 seen = ""
result = []

for ch in word:
    if ch not in seen:
        count = 0
        for other in word:
            if other == ch:
                count += 1
        result.append(f"{ch}: {count}")
        seen += ch

print(", ".join(result))