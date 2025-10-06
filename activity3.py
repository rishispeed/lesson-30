class Student:
    def __init__(self,name):
        self.name=name
        self.__hours=0
    def study(self,hrs):
        self.__hours +=hrs

    def progress(self):
        print(f"{self.name} studied for{self.__hours} hours in total")

student1=Student("Max")
student1.study(6)
student1.study(8)
student1.progress()