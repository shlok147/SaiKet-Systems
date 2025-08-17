def display_tasks(tasks):
    """
    Displays the current tasks with their completion status.
    """
    if not tasks:
        print("Your to-do list is empty! Add some tasks.")
        return

    print("\n--- Your To-Do List ---")
    for task_id, task_info in tasks.items():
        status = "✓" if task_info['completed'] else " "
        print(f"[{status}] Task {task_id}: {task_info['description']}")
    print("-----------------------\n")
    
def display_completed_task(tasks):
    
    if not tasks:
        print("Your to-do list is empty! Add some tasks.")
        return
    
    task_complete = []
    for task_id,task_info in tasks.items():
        if task_info["completed"] == True:
            task_complete.append(task_id)
    
    if len(task_complete)!=0 :
        print("\n--- Your Completed To-Do List ---")
        for task_id,task_info in tasks.items():
            if(task_info["completed"]==True):
                print(f"[✓] Task {task_id}: {task_info['description']}")
    else:
        print("\n--- No one task is Completed ---\n")
    return task_complete

def add_task(tasks, next_id):
    """
    Prompts the user for a new task and adds it to the dictionary.
    """
    description = input("Enter the new task: ").strip()
    if description:
        tasks[next_id] = {'description': description, 'completed': False}
        print(f"Task '{description}' added successfully.")
        return next_id + 1
    else:
        print("Task description cannot be empty.")
        return next_id

def mark_task_completed(tasks):
    """
    Prompts the user for a task ID and marks it as completed.
    """
    display_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("Enter the ID of the task to mark as completed: "))
        if task_id in tasks:
            tasks[task_id]['completed'] = True
            print(f"Task {task_id} marked as completed.")
        else:
            print("Invalid task ID. Please try again.")
    except ValueError:
        print("Invalid input. Please enter a number.")
        
def remove_mark_task_completed(tasks):
    """
    Prompts the user added task in marked as completed it can remove on comleted task it.
    """
    
    completed_task =display_completed_task(tasks)
    if not completed_task:
        return
    
    try:
        task_id = int(input("Enter the ID for the Mentioned tasks to remove form completed: "))
        if task_id in completed_task:
            tasks[task_id]['completed']=False
            print(f"Task {task_id} Remove marked as completed.")
        else:
            print("Invalid task ID. Please try again.")
    except :
        print("Invalid input. Please enter a number.")        

def main():
    """
    The main function to run the to-do list application.
    """
    tasks = {}
    next_task_id = 1

    while True:
        print("--- Menu ---")
        print("1. View tasks")
        print("2. Add a new task")
        print("3. Mark a task as completed")
        print("4. Remove Mark a task as completed")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            display_tasks(tasks)
        elif choice == '2':
            next_task_id = add_task(tasks, next_task_id)
        elif choice == '3':
            mark_task_completed(tasks)
        elif choice == '4':
            remove_mark_task_completed(tasks)
        elif choice == '5':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number from the menu.")

if __name__ == "__main__":
    main()