# Feature update applied
name = input("Enter Full Name: ")
address = input("Enter Address: ")
age = int(input("Enter Age: "))

print("\nAvailable Courses:")
print("1. BSIT")
print("2. BSCS")
course_choice = input("Select course (1 or 2): ")

course = "BSIT" if course_choice == "1" else "BSCS"

subjects = int(input("Enter number of subjects: "))
rate = 1500
total = subjects * rate

print("\n--- ENROLLMENT SUMMARY ---")
print("Name:", name)
print("Address:", address)
print("Age:", age)
print("Course:", course)
print("Number of Subjects:", subjects)
print("Total Payment:", total)
