# Student Attendance Manager

attendance = {}

def mark_attendance():
    name = input("Enter student name: ")
    status = input("Enter status (P for Present / A for Absent): ").strip().upper()
    if status not in ["P", "A"]:
        print("Invalid status! Use P or A.\n")
        return
    attendance[name] = status
    print(f"Attendance marked for {name} as {status}.\n")

def view_attendance():
    if not attendance:
        print("No attendance records found.\n")
        return
    print("\n--- Attendance List ---")
    for name, status in attendance.items():
        print(f"{name}: {'Present' if status == 'P' else 'Absent'}")
    print()

def calculate_present_percentage():
    if not attendance:
        print("No data to calculate.\n")
        return
    total = len(attendance)
    present_count = sum(1 for s in attendance.values() if s == "P")
    percentage = (present_count / total) * 100
    print(f"Present Percentage: {percentage:.2f}%\n")

def save_data():
    with open("attendance.txt", "w") as f:
        for name, status in attendance.items():
            f.write(f"{name},{status}\n")
    print("Data saved successfully!\n")

def load_data():
    try:
        with open("attendance.txt", "r") as f:
            for line in f:
                name, status = line.strip().split(",")
                attendance[name] = status
        print("Data loaded successfully!\n")
    except FileNotFoundError:
        print("No saved data found.\n")

# Main menu
load_data()
while True:
    print("1. Mark Attendance")
    print("2. View Attendance")
    print("3. Calculate Present Percentage")
    print("4. Save & Exit")
    
    choice = input("Enter choice: ")
    
    if choice == "1":
        mark_attendance()
    elif choice == "2":
        view_attendance()
    elif choice == "3":
        calculate_present_percentage()
    elif choice == "4":
        save_data()
        break
    else:
        print("Invalid choice. Try again.\n")
