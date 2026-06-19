def Task():
    Tasks = [] #Empty list
    print("*----*----WELCOME TO THE TASK MANAGMENT APP----*----*")

    Total_task = int(input("Enter How  Many task YOu Want To Add....? ")) #5
    for i in range(1, Total_task+1):
        Task_name = input (f"Enter Task : {i} = ") # enter task 3
        Tasks.append(Task_name)


    print(f"Today's Tasks are\n{Tasks}")

    while True:
        operation = int(input ("Enter 1-Add\n2-Update\n3-Delete\n4-View\n5-Exit/Stop/"))
        if operation == 1:
            add = input ("Enter Task You Want To Add = ")
            Tasks.append(add)
            print(f"Task{add} Has Been Successfully Added....")

        elif operation == 2:
            Updated_val = input("Enter The Task Name You Want To Update =  ")
            if Updated_val in Tasks:
                upd = input ("Enter New Task = ")
                index = Tasks.index(Updated_val)#2
                Tasks[index] = upd
                print(f"Updated Task{upd}")

        elif operation == 3:
            del_val = input("Which Task You Want To Delete = ")
            if del_val in Tasks:
                index = Tasks.index(del_val)
                del Tasks[index]
                print(f"Task{del_val}Has Been Deleted....")

        elif operation == 4:
            print(f"Total Tasks = {Tasks}")

        elif operation == 5:
            print("Closing The Program.....!")
            break

        else:
            print("Invalid Input")             

                
Task()                

        