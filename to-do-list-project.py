def to_do_list():
    task = []
    while True:
        print("1. Add task ")
        print("2. Remove task ")
        print("3. Show task ")
        print("4. Quit ")
        choose = input("Enter choice(1,2,3,4)")
        if choose == "1":
            add_task = input("Add task :")
            task.append(add_task)
        elif choose == "2":
            remove_task = input("Remove task :")
            if remove_task in task:
                task.remove(remove_task)
            else:
                print("Task not found")
        elif choose == "3":
            print("task :")
            for i, show in enumerate(task, start=1):
                print(i, "-", show)

        elif choose == "4":
            break
        else:
            print("invalid credintials")


to_do_list()
