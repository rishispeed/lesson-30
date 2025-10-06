class Triangle:
    def __init__(self,a,b):
        self.a=a
        self.b=b
        

    def area(self):
        print("Area of the triangle is :", self.a*self.b*0.5)

triangle1=Triangle(10,6)
triangle2=Triangle(5,4)
for shape in (triangle1,triangle2):
    shape.area()