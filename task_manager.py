
import sqlite3
from datetime import datetime

DB_NAME = "tasks.db"


def connect_db():
    """Connect to the SQLite database."""
    return sqlite3.connect(DB_NAME)


def create_table():
    """Create the tasks table if it does not exist."""
    with connect_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                status TEXT DEFAULT 'Pending',
                created_at TEXT
            )
        """)


def add_task(title, description=""):
    """Add a new task."""
    title = title.strip()

    if not title:
        raise ValueError("Task title cannot be empty.")

    with connect_db() as conn:
        cursor = conn.execute(
            """INSERT INTO tasks
               (title, description, status, created_at)
               VALUES (?, ?, ?, ?)""",
            (title, description.strip(), "Pending",
             datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        )
        return cursor.lastrowid


def view_tasks():
    """Retrieve all tasks."""
    with connect_db() as conn:
        cursor = conn.execute(
            "SELECT id, title, description, status, created_at FROM tasks"
        )
        return cursor.fetchall()


def update_task(task_id, title, description):
    """Update an existing task."""
    title = title.strip()

    if not title:
        raise ValueError("Task title cannot be empty.")

    with connect_db() as conn:
        cursor = conn.execute(
            """UPDATE tasks
               SET title = ?, description = ?
               WHERE id = ?""",
            (title, description.strip(), task_id)
        )
        return cursor.rowcount > 0


def complete_task(task_id):
    """Mark a task as completed."""
    with connect_db() as conn:
        cursor = conn.execute(
            "UPDATE tasks SET status = 'Completed' WHERE id = ?",
            (task_id,)
        )
        return cursor.rowcount > 0


def delete_task(task_id):
    """Delete a task using its ID."""
    with connect_db() as conn:
        cursor = conn.execute(
            "DELETE FROM tasks WHERE id = ?", (task_id,)
        )
        return cursor.rowcount > 0


def display_tasks():
    """Display all tasks in a readable format."""
    tasks = view_tasks()

    if not tasks:
        print("\nNo tasks found.")
        return

    print("\n--- TASK LIST ---")
    for task in tasks:
        print(f"\nID: {task[0]}")
        print(f"Title: {task[1]}")
        print(f"Description: {task[2]}")
        print(f"Status: {task[3]}")
        print(f"Created At: {task[4]}")


def main():
    create_table()

    while True:
        print("\n===== TASK MANAGEMENT SYSTEM =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Complete Task")
        print("5. Delete Task")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                title = input("Enter task title: ")
                description = input("Enter description: ")
                task_id = add_task(title, description)
                print(f"Task added successfully! ID: {task_id}")

            elif choice == "2":
                display_tasks()

            elif choice == "3":
                task_id = int(input("Enter task ID: "))
                title = input("Enter new title: ")
                description = input("Enter new description: ")

                if update_task(task_id, title, description):
                    print("Task updated successfully!")
                else:
                    print("Task not found.")

            elif choice == "4":
                task_id = int(input("Enter task ID: "))

                if complete_task(task_id):
                    print("Task marked as completed!")
                else:
                    print("Task not found.")

            elif choice == "5":
                task_id = int(input("Enter task ID: "))

                if delete_task(task_id):
                    print("Task deleted successfully!")
                else:
                    print("Task not found.")

            elif choice == "6":
                print("Thank you for using Task Management System!")
                break

            else:
                print("Invalid choice. Please select 1-6.")

        except ValueError as error:
            print(f"Input Error: {error}")
        except sqlite3.Error as error:
            print(f"Database Error: {error}")


if __name__ == "__main__":
    main()
  
