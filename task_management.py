
# ==================================
# TASK MANAGEMENT SYSTEM
# Python Mini Project
# ==================================

tasks = []

def add_task():
    task = input("Enter your task: ")
    tasks.append(task)
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def delete_task():
    view_tasks()
    if tasks:
        try:
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print("Deleted:", removed)
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number.")

def main():
    while True:
        print("\n===== TASK MANAGEMENT SYSTEM =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            print("Thank you for using Task Manager!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
  
    
