import pandas as pd
import os

def add_student():
    if not os.path.exists("studentdata.csv"):
        n = int(input("enter the number of student's you want to enter the records for: "))
        data_dict = {
                    "id":[],"name":[],"gender":[],"dob":[],"marks":[],"attendance":[]
                    }
        for i in range(n):
            id = input("enter student's roll number: ")
            name = input("enter student's name: ")
            name=name.lower()
            gender = input("enter student's gender (m/f): ")
            gender = gender.lower()
            dob = input("enter student's date of birth (DD/MM/YYYY): ")
            marks = input("enter student's marks out of 100: ")
            attendance = input("enter student's attendace in % : ")
            data_dict['id'].append(id)
            data_dict["name"].append(name)
            data_dict["gender"].append(gender)
            data_dict["dob"].append(dob)
            data_dict["marks"].append(marks)
            data_dict["attendance"].append(attendance)
            print("-"*10)
            print()
        df = pd.DataFrame(data_dict)
        df.to_csv("studentdata.csv",index=False)
        print("student records saved succesfully.")
    else:
        df = pd.read_csv("studentdata.csv",index_col=None)
        n = int(input("enter the number of student's you want to enter the records for: "))
        data_dict = {
            "id":[],"name":[],"gender":[],"dob":[],"marks":[],"attendance":[]
            }
        for i in range(n):
            id = input("enter student's roll number: ")
            name = input("enter student's name: ")
            name=name.lower()
            gender = input("enter student's gender (m/f): ")
            gender = gender.lower()
            dob = input("enter student's date of birth (DD/MM/YYYY): ")
            marks = input("enter student's marks out of 100: ")
            attendance = input("enter student's attendace in % : ")
            data_dict['id'].append(id)
            data_dict["name"].append(name)
            data_dict["gender"].append(gender)
            data_dict["dob"].append(dob)
            data_dict["marks"].append(marks)
            data_dict["attendance"].append(attendance)
            print("-"*10)
            print()

        df1 = pd.DataFrame(data_dict)
        final_df = pd.concat([df,df1],ignore_index=True)
        final_df.to_csv("studentdata.csv",index=False)
        print(n,"students added succesfully")

            
def remove_student():
    if os.path.exists("studentdata.csv"):
        id = input("enter student's roll number: ")
        df = pd.read_csv("studentdata.csv",index_col=None)
        index = df[df['id']==id].index
        final_df = df.drop(index)
        final_df.to_csv("studentdata.csv",index=False)
        print("record: ",df.iloc[index],"\nremoved succesfully")
    else:
        print("Add Some Students First.")

def view():
    if os.path.exists("studentdata.csv"):
        df = pd.read_csv("studentdata.csv")
        print(df)
    else:
        print("First Add Students.")
def calc():
    if os.path.exists("studentdata.csv"):
        df = pd.read_csv("studentdata.csv")
        print("Average Marks: ",df['marks'].mean())
        print("Average Attendance: ",df['attendance'].mean())

    else:
        print("Add Some Students First.")

def search():
    if os.path.exists("studentdata.csv"):
        df = pd.read_csv("studentdata.csv")
        id = input("enter roll number: ")
        results = df[df['id']==id]
        print(results)
    

while True:
    print("1.Enter Records For Students\n2.Remove Record for Student\n3.View The Data\n4.Search Record\n5.Calculate Average\n6.Quit")
    choice = int(input("enter choice(1/2/3/4/5/6): "))
    if choice == 1:
        print("--"*3,"Add Student","--"*3)
        add_student()
    elif choice == 2:
        print("--"*3,"Remove Student","--"*3)

        remove_student()
    elif choice ==3:
        print("--"*3,"View Student","--"*3)
        print()
        view()
    elif choice==4:
        print("--"*3,"Search Student","--"*3)

        search()
    elif choice==5:
        print("--"*3,"Calculate Student Average","--"*3)
        calc()
    elif choice==6:
        print("Exiting The System.")
        break
    else:
        print("enter a valid choice.")

        
