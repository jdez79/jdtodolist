# To-Do List Application
# Author: Your Name
# Description: A simple command-line To-Do List App with add, view, delete, and quit functionality.

# Storage for tasks
tasks = []

def show_menu():
    """Displays the main menu options to the user."""
    print("\n========== To-Do List ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Quit")
    print("================================")

def add_task():
    """Allows the user to add a new task to the list."""
    task = input("Enter the task: ").strip()
    if task:
        tasks.append(task)
        print(f"✅ Task added: {task}")
    else:
        print("⚠️ Task cannot be empty.")

def view_tasks():
    """Displays all tasks in the list."""
    if not tasks:
        print("⚠️ No tasks available.")
    else:
        print("\n📋 Your To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def delete_task():
    """Deletes a task based on user input."""
    if not tasks:
        print("⚠️ No tasks to delete.")
        return

    try:
        view_tasks()
        task_num = int(input("Enter the task number to delete: "))
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            print(f"🗑️ Task deleted: {removed}")
        else:
            print("⚠️ Invalid task number.")
    except ValueError:
        print("⚠️ Please enter a valid number.")

def main():
    """Main function to run the To-Do List Application."""
    print("🎉 Welcome to the To-Do List App!")

    while True:
        show_menu()
        try:
            choice = input("Enter your choice (1-4): ").strip()

            if choice == "1":
                add_task()
            elif choice == "2":
                view_tasks()
            elif choice == "3":
                delete_task()
            elif choice == "4":
                print("👋 Goodbye! Thanks for using the To-Do List App.")
                break
            else:
                print("⚠️ Invalid choice. Please select a valid option (1-4).")
        except Exception as e:
            print(f"⚠️ An unexpected error occurred: {e}")
        finally:
            print("\n--- Returning to main menu ---")

# Run the app
if __name__ == "__main__":
    main()