class student:
    name="Pranjal"
    age=23

    def study(self):
        print("Student is studying")

student1=student()
print(student1.name)
student1.study()


# 5. Constructor – __init__()
# Constructor ek special method hai jo object create hote hi automatically call hota hai.
class studentM:
     def __init__(self,name,age):
         self.name=name
         self.age=age

student2 =studentM("Pranjal",22)
student3=studentM("Rahul",23)
print(student1.name)
print(student3.name)


class car:
    brand="BMW"
    color="Red"     

carinfo=car()
print(carinfo.brand)       
print(carinfo.color)

#2
class studentC:
    def __init__(self,name,age):
        self.name=name

        self.age=age
studentE= studentC("P",23)      
print(studentE.name)  