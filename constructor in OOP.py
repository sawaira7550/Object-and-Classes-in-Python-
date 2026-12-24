class Student:
  def __init__(self,name,grade,subject,age):
    self.name=name
    self.grade=grade
    self.subject=subject
    self.age=age
student1=Student(name="Sana",grade="12",subject="CS",age="22")
print(student1.name)
print(student1.grade)
print(student1.subject)
print(student1.age)

student2=Student(name="Saim",grade="12",subject="CS",age="21")
print(student2.name)
print(student2.grade)
print(student2.subject)
print(student2.age)

student3=Student(name="Rayan",grade="12",subject="CS",age="21")
print(student3.name)
print(student3.grade)
print(student3.subject)
print(student3.age)



## Same code but take value from user
class Student:
  def __init__(self,name,grade,subject,age):
    self.name=name
    self.grade=grade
    self.subject=subject
    self.age=age
name=input("Enter the name: ")    
age=input("Enter the age: ")
grade=input("Enter the Grade: ")
subject=input("Enter the Subject: ")
student1=Student(name,grade,subject,age)
print(student1.name)
print(student1.grade)
print(student1.subject)
print(student1.age)
name=input("Enter the name: ")    
age=input("Enter the age: ")
grade=input("Enter the Grade: ")
subject=input("Enter the Subject: ")
student2=Student(name,grade,subject,age)
print(student2.name)
print(student2.grade)
print(student2.subject)
print(student2.age)
name=input("Enter the name: ")    
age=input("Enter the age: ")
grade=input("Enter the Grade: ")
subject=input("Enter the Subject: ")
student3=Student(name,grade,subject,age)
print(student3.name)
print(student3.grade)
print(student3.subject)
print(student3.age)

## Same code with for loop
class Student:
    def __init__(self, name, grade, subject, age):
        self.name = name
        self.grade = grade
        self.subject = subject
        self.age = age

students = []

for i in range(3):
    name = input("Enter the name: ")
    age = input("Enter the age: ")
    grade = input("Enter the Grade: ")
    subject = input("Enter the Subject: ")

    student = Student(name, grade, subject, age)
    students.append(student)

for student in students:
    print(student.name)
    print(student.grade)
    print(student.subject)
    print(student.age)
