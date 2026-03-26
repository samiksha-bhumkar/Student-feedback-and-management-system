print("*..........student feedback.......*")
def add_feedback():
    name=input("Enter your name: ")
    rollno=input("Enter your rollno: ")
    feedback=input("Enter your feedback: ")
    with open("feedback.txt", "a") as f:     # append function
        f.write(name + " : " + rollno + ":" + feedback + "\n")
    print("Feedback added successfully!\n")
def display_feedback():
    with open("feedback.txt", "r") as f:  #read all the data in the feedback
        data=f.read()
        print("\nAll Feedback displayed successfully!\n")
        print(data)
def search_feedback():
    name=input("Enter student name to search: ").lower()
    found=False
    with open("feedback.txt","r") as f:
        for i in f:
            if name in i.lower():
                print("Found:",i)
                found = True
                if not found:
                    print("Feedback not found!\n")
def analize_feedback():
        positive=["good","excellent,nice,very nice,super,great,awesome,outstanding"]
        negative=["bad","not good","worst","poor"]
        p_count=0
        n_count=0
        with open("feedback.txt", "r") as f:
            data = f.read().lower()
            for i in positive:
                p_count+=1
            for j in negative:
                n_count+=1
        print("\n Positive count and negative count")
        print("Positive count is",p_count)
        print("Negative count is",n_count)
        print(n_count)
def exit():
    print("Thank you for using this program")
while True:
    print("**STUDENT FEEDBACK SYSTEM")
    print("1. Add feedback")
    print("2. Display feedback")
    print("3. Search feedback")
    print("4. Analize feedback")
    print("5. Exit")

    choice=int(input("Enter your choice: "))
    if choice==1:
        add_feedback()
    elif choice==2:
        display_feedback()
    elif choice==3:
        search_feedback()
    elif choice==4:
        analize_feedback()
    elif choice==5:
        exit()
        break
    else:
        print("Please enter a valid choice")


