students =[]

def add_student():
    name = input("Enter student name:")
    mark = int(input("Enter student mark:"))
    info = {
        "name": name,
        "mark": mark
    }
    students.append(info)
    print("Successfully Added!!")
    
def view_student():
    if len(students) == 0:
        print("There is no student record!")
    else:
        for i in students:
            print(i["name"], "with a score of ", i["mark"])

def search_student():
    n=input("Enter the name you want to search:")
    for i in students:
        if n == i["name"]:
            print("Student found = ",i)
        else:
            print("Student not found")

def first_mark(): 
    name = students[0]["name"]
    high = students[0]["mark"]
    for i in students:
        if i["mark"] > high:
            high = i["mark"]
            name = i["name"]
    print(f"The highest scored student is {name} with a score of {high}")

while(True):
    print("---- Student Management System ----")
    print("Options[1/2/3/4/5]:")
    print("1: Add a student record")
    print("2: View student record")
    print("3: Search a record by name")
    print("4: Finding the first scored student")
    print("5: Exit")
    
    choice = int(input("Enter your Option:"))
    if choice==1:
        add_student()
    elif choice==2:
        view_student()
    elif choice==3:
        search_student()
    elif choice==4:
        first_mark()
    elif choice==5:
        print("Thank You!!")
        break
    else:
        print("Invalid Option")
        
        

    