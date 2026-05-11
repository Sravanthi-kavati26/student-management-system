class Person:
  def __init__(self,name,age):
    self.name=name
    self.age=age
  def display(self):
    print(f"Name:{self.name}")
    print(f"age:{self.age}")
class Student(Person):
  def __init__(self,name,age,rollno,marks):
    super().__init__(name,age)
    self.rollno=rollno
    self.marks=marks
  def display_student(self):
    self.display()
    print(f"Rollno:{self.rollno}")
    print(f"marks:{self.marks}")
class Teacher(Person):
  def __init__(self,name,age,subject):
    super().__init__(name,age)
    self.subject=subject
  def display_teacher(self):
    
    self.display()
    print(f"Subject:{self.subject}")
class Admin(Person):
  def __init__(self, name, age,role):
    super().__init__(name, age)
    self.role=role
  def display_admin(self):
    self.display()
    print(f"role:{self.role}")
  def add_student(self,student_list):
    name=input("enter student name")
    age=int(input("enter age"))
    rollno=input("enter rollno")
    marks=int(input("enter marks"))

    student=Student(name,age,rollno,marks)
    student_list.append(student)

    print("student added by admin")

  def remove_student(self,student_list):
    rollno=input("enter rollno to remove")
    for s in student_list:
      if s.rollno==rollno:
        student_list.remove(s)
        print("student removed")
        return
    print("student not found")

  def update_marks(self,student_list):
    rollno=input("enter rollno")
    for s in student_list:
      if s.rollno==rollno:
        new_marks=int(input("enter new marks"))
        s.marks=new_marks
        print("marks updated")
        return
    print("student not found")
student_list=[]
admin=Admin("Principal",45,"System Admin")
while(True):
  print()
  print("----------Student Management System------------")
  print("please choose the option")
  print("1.add student")
  print("2.View student")
  print("3.add Teacher")
  print("4.Admin Panel")
  print("5.Exit")
  choice=input("Enter your choice")
  if choice=="1":
    name=input("Enter the New Student Name")
    age=int(input("Enter the age of Student"))
    rollno=input("Enter the rollno of Student")
    marks=int(input("Enter the marks of the Student"))

    student=Student(name,age,rollno,marks)
    student_list.append(student)
    print("Student added Successfully")
    student.display_student()
  elif choice=="2":
    if len(student_list)==0:
      print("No student found")
    else:
      for s in student_list:
        # print("\n------------")
        s.display_student()
  elif choice=="3":
    name=input("Enter the New Teacher name")
    age=int(input("Enter the age of Teacher"))
    subject=input("Enter their respective subject")
    teacher=Teacher(name,age,subject)
    print("\nTeacher Details")
    teacher.display_teacher()
  elif choice=="4":

    while(True):

      print("\n------ADMIN PANEL------")
      print("1.Display Admin")
      print("2.Add Student")
      print("3.Remove Student")
      print("4.Update Marks")
      print("5.Back")

      admin_choice=input("Enter Admin choice")

      if admin_choice=="1":
        admin.display_admin()

      elif admin_choice=="2":
        admin.add_student(student_list)

      elif admin_choice=="3":
        admin.remove_student(student_list)

      elif admin_choice=="4":
        admin.update_marks(student_list)

      elif admin_choice=="5":
        break
      else:
            print("Invalid Admin choice")
  elif choice=="5":
    print("Exiting Program")
    break
 


  
