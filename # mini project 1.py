# mini project 1

employees = []

def add_employee():
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    role = input("Enter role: ")
    salary = float(input("Enter salary: "))

    employee = {
        "name": name,
        "age": age,
        "role": role,
        "salary": salary
    }

    employees.append(employee)
    print("Employee added successfully!\n")

def display_employees():
    if not employees:
        print("No employees found.\n")
        return

    for i, emp in enumerate(employees):
        print(f"\nEmployee ID: {i}")
        print(f"Name: {emp['name']}")
        print(f"Age: {emp['age']}")
        print(f"Role: {emp['role']}")
        print(f"Salary: {emp['salary']}")
    print()
def update_employee():
    display_employees()
    try:
        index = int(input("Enter Employee ID to update: "))
        if index < len(employees):
            employees[index]["name"] = input("Enter new name: ")
            employees[index]["age"] = int(input("Enter new age: "))
            employees[index]["role"] = input("Enter new role: ")
            employees[index]["salary"] = float(input("Enter new salary: "))
            print("Employee updated successfully!\n")
        else:
            print("Invalid ID!\n")
    except:
        print("Error occurred!\n")
def delete_employee():
    display_employees()
    try:
        index = int(input("Enter Employee ID to delete: "))
        if index < len(employees):
            employees.pop(index)
            print("Employee deleted successfully!\n")
        else:
            print("Invalid ID!\n")
    except:
        print("Error occurred!\n")
def main():
    while True:
        print("=== Employee Management System ===")
        print("1. Add Employee")
        print("2. Display Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            display_employees()
        elif choice == "3":
            update_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice!\n")
            mani(n)

# mini project 2

def get_grade(avg):
    if avg >= 90:
        return 'A+'
    elif avg >= 75:
        return 'A'
    elif avg >= 60:
        return 'B'
    elif avg >= 50:
        return 'C'
    else:
        return 'Fail'
def print_report(student):
    print("\n------ REPORT CARD ------")
    print(f"Name: {student['name']}")
    
    print("\nMarks:")
    for subject, mark in student['marks'].items():
        print(f"{subject}: {mark}")
    
    total, avg = calculate_results(student['marks'])
    grade = get_grade(avg)
    
    print("\n-------------------------")
    print(f"Total: {total}")
    print(f"Average: {avg:.2f}")
    print(f"Grade: {grade}")
    print("-------------------------")
student = {
    "name": input("Enter student name: "),
    "marks": {
        "Maths": int(input("Enter Maths marks: ")),
        "Science": int(input("Enter Science marks: ")),
        "English": int(input("Enter English marks: "))
    }
}

print_report(student)

# mini project 3

cart = []
def add_product():
 name = input("Enter product name: ")
 price = float(input("Enter price: "))
 quantity = int(input("Enter quantity: "))

 product = {
 "name": name,
 "price": price,
 "quantity": quantity
 }

 cart.append(product)
 print(" Product added to cart!")

def remove_product():
 name = input("Enter product name to remove: ")

 for item in cart:
 if item["name"].lower() == name.lower():
 cart.remove(item)
 print(" Product removed!")
 return

 print(" Product not found")

def display_cart():
 if not cart:
 print("🛒 Cart is empty")
 return

 print(" Your Cart:")
 print("-" * 40)
 print(f"{'Name':<10}{'Price':<10}{'Qty':<5}{'Total':<10}")
 print("-" * 40)

 for item in cart:
 total = item["price"] * item["quantity"]
 print(f"{item['name']:<10}{item['price']:<10}{item['quantity']:<5}{total:<10}")

 print("-" * 40)

def total_bill():
 total = sum(item["price"] * item["quantity"] for item in cart)
 print(f" Total Bill: ₹{total}")

while True:
 print("\n===== Shopping Cart Menu =====")
 print("1. Add Product")
 print("2. Remove Product")
 print("3. View Cart")
 print("4. Total Bill")
 print("5. Exit")

 choice = input("Enter your choice: ")

 if choice == "1":
 add_product()
 elif choice == "2":
 remove_product()
 elif choice == "3":
 display_cart()
 elif choice == "4":
 total_bill()
 elif choice == "5":
 print(" Exiting cart system")
 break
 else:
 print(" Invalid choice")

 # mini project 4
users = {
    "admin": "admin123",
    "sai": "sai@123",
    "john": "john123"
}
def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users:
        
        if users[username] == password:
            print("✅ Login Successful!")
        else:
            print("❌ Incorrect Password!")
    else:
        print("⚠️ Username not found!")

        login()

        # mini project 5
visitors = set()
def add_visitor():
    name = input("Enter visitor name: ")
    
    if name in visitors:
        print("⚠️ Visitor already recorded!")
    else:
        visitors.add(name)
        print("✅ Visitor added!")
def show_visitors():
    print("\n👥 Unique Visitors:")
    for v in visitors:
        print(v)
    
    print(f"\nTotal Unique Visitors: {len(visitors)}")

# Main Loop
while True:
    print("\n1. Add Visitor")
    print("2. Show Visitors")
    print("3. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == '1':
        add_visitor()
    elif choice == '2':
        show_visitors()
    elif choice == '3':
        print("👋 Exiting...")
        break
    else:
        print("⚠️ Invalid choice!")

        # mini project 6

def format_sentence(name, product):
    sentence = f"{name} purchased {product} successfully."
    print("\n✅ Formatted Sentence:")
    print(sentence)
def show_padding(text):
    print("\n📌 Padding Examples (width = 30):")
    
    print("\nLeft Aligned  :")
    print(text.ljust(30, '-'))
    
    print("\nRight Aligned :")
    print(text.rjust(30, '-'))
    
    print("\nCenter Aligned:")
    print(text.center(30, '-'))
name = input("Enter your name: ")
product = input("Enter product name: ")
text = f"{name} - {product}"
format_sentence(name, product)
show_padding(text)

# mini project 7

account = {}

def create_account():
    name = input("Enter account holder name: ")
    balance = float(input("Enter initial balance: "))
    
    account["name"] = name
    account["balance"] = balance
    
    print("✅ Account created successfully!")

def deposit():
    amount = float(input("Enter amount to deposit: "))
    
    if amount > 0:
        account["balance"] += amount
        print("✅ Amount deposited!")
    else:
        print("⚠️ Invalid amount!")

def withdraw():
    amount = float(input("Enter amount to withdraw: "))
    
    if amount > account["balance"]:
        print("❌ Insufficient balance!")
    elif amount <= 0:
        print("⚠️ Invalid amount!")
    else:
        account["balance"] -= amount
        print("✅ Withdrawal successful!")
def check_balance():
    print("\n------ ACCOUNT DETAILS ------")
    print(f"Name   : {account.get('name', 'N/A')}")
    print(f"Balance: {account.get('balance', 0)}")
    print("------------------------------")

# Main Menu
while True:
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        create_account()
    elif choice == '2':
        if account:
            deposit()
        else:
            print("⚠️ Please create account first!")
    elif choice == '3':
        if account:
            withdraw()
        else:
            print("⚠️ Please create account first!")
    elif choice == '4':
        if account:
            check_balance()
        else:
            print("⚠️ Please create account first!")
    elif choice == '5':
        print("👋 Thank you!")
        break
    else:
        print("⚠️ Invalid choice!")
            
            # mini project 8
            
votes = {
    "Alice": 0,
    "Bob": 0,
    "Charlie": 0
}

def add_vote():
    print("\nCandidates:", ", ".join(votes.keys()))
    name = input("Enter candidate name: ")
    
    if name in votes:
        votes[name] += 1
        print("✅ Vote added!")
    else:
        print("⚠️ Candidate not found!")
def show_results():
    print("\n📊 Voting Results:")
    for candidate, count in votes.items():
        print(f"{candidate}: {count} votes")
def show_winner():
    winner = max(votes, key=votes.get)
    print(f"\n🏆 Winner: {winner} with {votes[winner]} votes")

# Main Menu
while True:
    print("\n1. Add Vote")
    print("2. Show Results")
    print("3. Show Winner")
    print("4. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == '1':
        add_vote()
    elif choice == '2':
        show_results()
    elif choice == '3':
        show_winner()
    elif choice == '4':
        print("👋 Voting ended!")
        break
    else:
        print("⚠️ Invalid choice!")

        # mini project 9

students = []
def add_student():
    name = input("Enter student name: ")
    courses = input("Enter courses (comma separated): ").split(',')
    
    student = {
        "name": name,
        "courses": [c.strip() for c in courses]
    }
    
    students.append(student)
    print("✅ Student added successfully!")
def update_courses():
    name = input("Enter student name to update: ")
    
    for student in students:
        if student["name"].lower() == name.lower():
            new_courses = input("Enter new courses (comma separated): ").split(',')
            student["courses"] = [c.strip() for c in new_courses]
            print("✅ Courses updated!")
            return
    
    print("⚠️ Student not found!")

def display_students():
    if not students:
        print("⚠️ No students found!")
        return
    
    print("\n📚 Student Details:")
    for student in students:
        print(f"\nName: {student['name']}")
        print("Courses:", ", ".join(student["courses"]))

# Main Menu
while True:
    print("\n1. Add Student")
    print("2. Update Courses")
    print("3. View Students")
    print("4. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == '1':
        add_student()
    elif choice == '2':
        update_courses()
    elif choice == '3':
        display_students()
    elif choice == '4':
        print("👋 Exiting system!")
        break
    else:
        print("⚠️ Invalid choice!")

        # mini project 10
def convert_number(num):
    print("\n🔄 Number Conversions:")
    print(f"Binary      : {bin(num)}")
    print(f"Octal       : {oct(num)}")
    print(f"Hexadecimal : {hex(num)}")

def format_number(num):
    print("\n📊 Formatted Number:")
    print(f"With commas : {num:,}")
def scientific_notation(num):
    print("\n🔬 Scientific Notation:")
    print(f"{num:.2e}")

# Main Program
num = int(input("Enter a number: "))

convert_number(num)
format_number(num)
scientific_notation(num)

