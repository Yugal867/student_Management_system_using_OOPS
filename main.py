class Student:
    all_students=[]
    def __init__(self,name,roll_number,marks):
        self.name=name
        self.roll_number=roll_number
        self.marks=marks
        
    @classmethod
    def find_student_by_roll(cls,roll):
        for student in cls.all_students:
            if student.roll_number==roll:
              return student
        return None
        
    def update_marks(self,new_marks):
        self.marks=new_marks
       
        
    def show_details(self):
        print("\n =====Students Details ======")
        print(f"Name: {self.name}")
        print(f"Roll_Number:{self.roll_number}")
        print(f"marks: {self.marks}")
      
    @classmethod
    def add_students(cls):
        name=input("Enter Student Name:")
        roll=input("Enter Student roll number:")
        marks=int(input("Enter student marks:"))
        student=cls(name,roll,marks)
        cls.all_students.append(student)
        print(f"Student {name} added Successfully!")
        
    @classmethod
    def Update_students_marks(cls):
        roll=input("Enter Student roll number to update marks:")
        student=cls.find_student_by_roll(roll)
        if student:
            new_marks=int(input("Enter the new marks:"))
            student.update_marks(new_marks)
            print(f"Marks for {student.name} update successfully!")
        else:
            print("Student not found!")
    
    @classmethod
    def Show_all_students(cls):
        if not  cls.all_students:
            print("No Student Found!")
            return 
        for student in cls.all_students:
             student.show_details()
def menu():
    while True:
        print("\n ========Student Management System ========")
        print("1. Add Student")
        print("2. Update Marks")
        print("3. Show All Student")
        print("4. Exist")
        
        choice =input("Enter your Choices(1-4): ")
        
        if choice == '1':
            Student.add_students()   
        elif choice =='2':
            Student.Update_students_marks()
        elif choice =='3':
            Student.Show_all_students()
        elif choice =='4':
            print("Existing Student Management System. Goodbye!")
            break
        else:
            print("Ivalid Choice Please Try again.")  

if __name__=="__main__":
    menu()