x = {20,50,70}
y = {50,60,90}

print("The original set x is : ", x)
print("The original set y is : ", y)

# Union of two sets
z = x.union(y)
print("The union of two sets is : ", z)

# Intersection of two sets
z = x.intersection(y)
print("The intersection of two sets is : ", z)

# Subset of two sets
print("Is x a subset of y ? : ", x.issubset(y))
print("Is y a subset of x ? : ", y.issubset(x))