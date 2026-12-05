
  
# ==================================
# TASK MANAGEMENT SYSTEM
# Python Mini Project
# ==================================

tasks = []

def add_task():
    task = input("Enter your task: ").strip()
    if task:
        tasks.append({"name": task, "completed": False})
        print("Task added successfully!")
    else:
        print("Task cannot be empty!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, 1):
            status = "Completed" if task["completed"] else "Pending"
            print(f"{i}. {task['name']} - {status}")

def delete_task():
    view_tasks()
    if tasks:
        try:
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print("Deleted:", removed["name"])
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number.")

def complete_task():
    view_tasks()
    if tasks:
        try:
            num = int(input("Enter task number to complete: "))
            if 1 <= num <= len(tasks):
                tasks[num - 1]["completed"] = True
                print("Task marked as completed!")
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
        print("4. Mark Task as Completed")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            complete_task()
        elif choice == "5":
            print("Thank you for using Task Manager!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
    
