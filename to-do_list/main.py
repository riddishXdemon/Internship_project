todo_list=[]

def add_task():
    task=input("Enter a new task: ")
    todo_list.append({"Task":task,"Status":"pending"})
    print("New Task Added successfully!\n")

def view_task():
    print("Your To-Do List:")
    if len(todo_list)==0:
        print("Zero Pending Task")
    else:
        for index, task in enumerate(todo_list,1):    
            print(f"{index}:{task["Task"]}-{task["Status"]}")
        print("\n")

def remove_task():
    if len(todo_list)==0:
        print("To-Do list is Empty!\n")
    else:
        try:
            searchIndex=int(input("Enter the task number that you want to remove:"))-1
            if 0 <= searchIndex < len(todo_list):
                remove_task=todo_list.pop(searchIndex)
                print(f"Removed task:{remove_task["Task"]}\n")
            else:
                print("Invalid task number.\n")
        except ValueError:
            print("Please Enter a valid task number")

def task_completed():
     if len(todo_list)==0:
        print("To-Do list is Empty!\n")
     else:
        try:
            searchIndex=int(input("Enter the task number that you want to mark as complete:"))-1
            if 0 <= searchIndex < len(todo_list):
               todo_list[searchIndex]["Status"]="Task Completed"
               print(f" task {todo_list[searchIndex]["Task"]} has been marked as completed.")
            else:
                print("Invalid task number.\n")
        except ValueError:
            print("Please Enter a valid task number")

def menu():
    while(True):
        print("----Mian Menu----")
        print("1. Add a new task")
        print("2. View all tasks")
        print("3. Remove a task")
        print("4. Mark a task as completed")
        print("5. Exit")

        choice=input("Enter Your Choice:\n")
        if choice=="1":
            add_task()
        elif choice=="2":
            view_task()
        elif choice=="3":
            remove_task()
        elif choice=="4":
            task_completed()
        elif choice=="5":
            print("Exiting the to do list..")
            exit()
        else:
            print("Invalid Choice!")
menu()