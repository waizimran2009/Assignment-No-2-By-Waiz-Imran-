# --------------------------------------
# 📘 PYTHON ASSIGNMENT NO.2 (By Waiz Imran)
# --------------------------------------

# ===============================
# QUESTION NO 1
# Bonus Calculation based on Service Years
# ===============================

print("="*50)
print("📌 QUESTION 5: EMPLOYEE BONUS CALCULATION")
print("="*50)

salary = int(input("Enter your salary: "))
years = int(input("Enter your years of service: "))

print("💼 Employee Details")
print("-"*40)
print("Salary:",salary)
print("years are:",years)

if years > 5:
    bonus_percentage = 5
    bonus_amount = (salary * bonus_percentage) / 100
    net_salary = salary + bonus_amount
    print("🎉 Eligible for Bonus!")
    print(f"bonus is: {bonus_percentage}%")
    print(f"bonus amount: {bonus_amount}")
    print(f"net salary: {net_salary}")
else:
    print("\n❌ Not Eligible for Bonus (Need > 5 years service)")

print("="*50)


# ===============================
# QUESTION NO 2
# Voting Eligibility
# ===============================

print("="*50)
print("📌 QUESTION 2: VOTING ELIGIBILITY CHECKER")
print("="*50)

age = int(input("Enter your age: "))
if age > 17:
    print("✅ Congratulations! You are eligible for voting.")
else:
    print("❌ Sorry, you are not eligible for voting yet.")

print("="*50)


# ===============================
# QUESTION NO 3
# Even or Odd Number Checker
# ===============================

print("="*50)
print("📌 QUESTION 3: EVEN OR ODD CHECKER")
print("="*50)

num = int(input("Enter a number: "))
if num % 2 == 0:
    print(f"The number {num} is ➝ EVEN ✅")
else:
    print(f"The number {num} is ➝ ODD ❌")

print("="*50)


# ===============================
# QUESTION NO 4
# Divisible by 7 Checker
# ===============================

print( "="*50)
print("📌 QUESTION 4: DIVISIBLE BY 7 CHECKER")
print("="*50)

number = int(input("Enter a number: "))
if number % 7 == 0:
    print(f"✅ The number {number} is divisible by 7")
else:
    print(f"❌ The number {number} is NOT divisible by 7")

print("="*50)


# ===============================
# QUESTION NO 5
# Multiple of 5 Checker
# ===============================

print("="*50)
print("📌 QUESTION 5: MULTIPLE OF 5 CHECKER")
print("="*50)

num = int(input("Enter a number: "))
if num % 5 == 0:
    print("Hello 👋 (Multiple of 5)")
else:
    print("Bye 👋 (Not a Multiple of 5)")

print("="*50)


# ===============================
# QUESTION NO 6
# Last Digit Finder
# ===============================

print("="*50)
print("📌 QUESTION 6: LAST DIGIT FINDER")
print("="*50)

value = input("Enter a number: ")
print(f"🔎 The last digit is ➝ {value[-1]}")

print("="*50)


# ===============================
# QUESTION NO 7
# Square or Rectangle Checker
# ===============================

print( "="*50)
print("📌 QUESTION 7: SQUARE OR RECTANGLE")
print("="*50)

length = int(input("Enter the length: "))
breadth = int(input("Enter the breadth: "))

if length == breadth:
    print("✅ It is a Square.")
else:
    print("📏 It is a Rectangle.")

print("="*50)


# ===============================
# QUESTION NO 8
# Greatest of Two Numbers
# ===============================

print("="*50)
print("📌 QUESTION 8: GREATER VALUE FINDER")
print("="*50)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print(f"{a} is greater than {b}")
elif b > a:
    print(f"{b} is greater than {a}")
else:
    print("Both are equal")

print("="*50)


# ===============================
# QUESTION NO 9
# Discount Checker
# ===============================

print( "="*50)
print("📌 QUESTION 9: DISCOUNT CHECKER")
print("="*50)

quantity = int(input("Enter the quantity: "))
cost = quantity * 100

if cost > 1000:
    discount = cost * 0.10
    cost -= discount

print(f"🛒 Total Cost: {cost}")
print("="*50)


# ===============================
# QUESTION NO 10
# Grading System
# ===============================

print( "="*50)
print("📌 QUESTION 10: GRADE CHECKER")
print("="*50)

marks = int(input("Enter your marks: "))

if marks < 25:
    grade = "F"
elif marks <= 45:
    grade = "E"
elif marks <= 50:
    grade = "D"
elif marks <= 60:
    grade = "C"
elif marks <= 80:
    grade = "B"
else:
    grade = "A"

print(f"🎓 Your Grade is: {grade}")
print("="*50)


# ===============================
# QUESTION NO 11
# Attendance Checker
# ===============================

print( "="*50)
print("📌 QUESTION 11: ATTENDANCE CHECKER")
print("="*50)

classes_held = int(input("Enter number of classes held: "))
classes_attended = int(input("Enter number of classes attended: "))
attendance_percentage = (classes_attended / classes_held) * 100

print(f"📊 Attendance: {attendance_percentage:.2f}%")

if attendance_percentage >= 75:
    print("✅ Allowed to sit in exam")
else:
    print("❌ Not allowed to sit in exam")

print("="*50)


# ===============================
# QUESTION NO 12
# Attendance Checker with Medical Cause
# ===============================

print( "="*50)
print("📌 QUESTION 12: ATTENDANCE WITH MEDICAL CHECKER")
print("="*50)

classes_held = int(input("Enter number of classes held: "))
classes_attended = int(input("Enter number of classes attended: "))
attendance_percentage = (classes_attended / classes_held) * 100
medical_cause = input("Do you have a medical cause? (Y/N): ").strip().upper()

print(f"📊 Attendance: {attendance_percentage:.2f}%")

if attendance_percentage >= 75 or medical_cause == "Y":
    print("✅ Allowed to sit in exam")
else:
    print("❌ Not allowed to sit in exam")

print("="*50)


# ===============================
# QUESTION NO 13
# Leap Year Checker
# ===============================

print( "="*50)
print("📌 QUESTION 13: LEAP YEAR CHECKER")
print("="*50)

year = int(input("Enter a year: "))
if year % 400 == 0:
    print(f"{year} ➝ Leap Year ✅")
elif year % 100 == 0:
    print(f"{year} ➝ NOT a Leap Year ❌")
elif year % 4 == 0:
    print(f"{year} ➝ Leap Year ✅")
else:
    print(f"{year} ➝ NOT a Leap Year ❌")

print("="*50)


# ===============================
# QUESTION NO 14
# Service Rules for Male & Female Employees
# ===============================

print( "="*50)
print("📌 QUESTION 14: JOB SERVICE RULES")
print("="*50)

age = int(input("Enter your age: "))
gender = input("Enter gender (M/F): ").upper()
marital_status = input("Enter marital status (Y/N): ").upper()

if gender == "F":
    print("👩 You will work only in Urban Areas")
elif gender == "M":
    if 20 <= age <= 40:
        print("👨 You may work Anywhere")
    elif 40 < age <= 60:
        print("👨 You will work only in Urban Areas")
    else:
        print("❌ ERROR: Invalid Age")
else:
    print("❌ ERROR: Invalid Gender")

print("="*50)


# ===============================
# QUESTION NO 15
# Oldest and Youngest Finder
# ===============================

print("="*50)
print("📌 QUESTION 15: OLDEST & YOUNGEST CHECKER")
print("="*50)

a = int(input("Enter age of first person: "))
b = int(input("Enter age of second person: "))
c = int(input("Enter age of third person: "))

oldest = max(a, b, c)
youngest = min(a, b, c)

print(f"👴 Oldest Age ➝ {oldest}")
print(f"🧒 Youngest Age ➝ {youngest}")

print("="*50)
