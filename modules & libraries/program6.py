from shapes import circle, rectangle

r=int(input("Enter radius of circle : "))
print("Area of Circle : ",circle.area(r))
print("Circumference of Circle : ",circle.circumference(r))

l=int(input("Enter length of rectangle : "))
b=int(input("Enter breadth of rectangle : "))
print("Area of Rectangle : ",rectangle.area(l,b))
print("Perimeter of Rectangle : ",rectangle.perimeter(l,b))