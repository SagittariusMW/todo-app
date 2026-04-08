def task():
    tasks = []
    print("-----Welcome to Task Management App-----")

    try:
        total_tasks = int(input("Enter number of tasks you want to add: "))
    except ValueError:
        print("Invalid input! Starting with empty list.")
        total_tasks = 0

    for i in range(1, total_tasks + 1):
        tasks.append(input(f"Task {i}: "))

    print("\nToday's tasks are:")
    for i in range(len(tasks)):
        print(i + 1, "-", tasks[i])

    while True:
        try:
            operation = int(input("\nEnter \n1.Add\n2.Update\n3.Delete\n4.View\n5.Quit\n"))
        except ValueError:
            print("Please enter a valid number!")
            continue

        match operation:
            case 1:
                add = input("Enter the task: ")
                tasks.append(add)
                print("Task added successfully")

            case 2:
                upt = int(input("Enter the task number to be updated: "))
                if 1 <= upt <= len(tasks):
                    add = input("Enter the new task: ")
                    tasks[upt - 1] = add
                    print("Updated To-do list:")
                    for i in range(len(tasks)):
                        print(i + 1, "-", tasks[i])
                else:
                    print("No such task found")

            case 3:
                dele = int(input("Enter the task number to be deleted: "))
                if 1 <= dele <= len(tasks):
                    print("Deleted Task:", tasks[dele - 1])
                    del tasks[dele - 1]
                else:
                    print("No such task found")

            case 4:
                print("To-do List:")
                for i in range(len(tasks)):
                    print(i + 1, "-", tasks[i])

            case 5:
                print("Closing the program..........")
                break

            case _:
                print("Enter a valid choice.")

task()
