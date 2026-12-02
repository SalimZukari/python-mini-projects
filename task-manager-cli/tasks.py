import csv
from collections import defaultdict
TASK_FILE = "task.csv"

def add_new_task(task):
    status = False
    with open(TASK_FILE, mode='a',newline='') as file:
        writer = csv.writer(file)
        writer.writerow([task, status])
    print("Task added successfully!")

def read_tasks():
    tasks = []
    with open(TASK_FILE, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip the header row
        for row in reader:
            if len(row) == 2:  # Ensure the row has exactly 2 columns
                task, status = row
                tasks.append({"task": task, "status": status})
    return tasks

def mark_completed(n):
    tasks = read_tasks()
    n = int(n)  # Convert input to integer
    if n > len(tasks):
        print(f"Current number of tasks is {len(tasks)}")
    elif n <= 0:
        print("Can't have zero or negative task numbers")
    else:
        tasks[n - 1]["status"] = "True"  # Update the status to "True"
        write_tasks_to_file(tasks)  # Save the updated tasks back to the CSV file
        print(f"Task {n} marked as completed.")
    
def delete_task(n):
    tasks= read_tasks()
    n = int(n)
    if n > len(tasks):
        print(f"Current number of tasks is {len(tasks)}")
    elif n <= 0:
        print("Can't have zero tasks")
    else:
        tasks.pop(n-1)
        write_tasks_to_file(tasks)
        print(f"Task {n} deleted successfully!")
def write_tasks_to_file(tasks):
    # Write the updated list of tasks back to the CSV file
    with open(TASK_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["task", "status"])  # Write header
        for task in tasks:
            writer.writerow([task["task"], task["status"]])

def main():
    print("Welcome to task tracker")
    while True:
        print("\nMenu:")
        print("1. Add a new task")
        print("2. Read all tasks")
        print("3. Mark a task completed")
        print("4. Delete a task")
        print("5. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == '1':
            task = input("Enter a new task ")
            add_new_task(task)
        
        elif choice == '2':
            read_tasks()
        
        elif choice == '3':
            n = input("Enter the task number you wish to mark as completed: ")
            mark_completed(n)
        elif choice == '4':
            n = input("Enter the task number you wish to delete: ")
            delete_task(n)
        elif choice == '5':
            print("Exiting... Goodbye!")
            break
        
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    # Create the CSV file with headers if it doesn't exist
    try:
        with open(TASK_FILE, mode='x', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["task, status"])
    except FileExistsError:
        pass

    main()




