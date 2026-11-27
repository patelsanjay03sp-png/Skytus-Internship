# Create a nested list
my_list = [
    [54,56,34],
    [43,54,33],
    [35,67,89]
]

# Display the nested list
print("Nested List : ",my_list)

# Access a specific inner element
print("Element : ",my_list[1][2])

print("54 Number appears in the list : ",my_list[0].count(54) + my_list[1].count(54) + my_list[2].count(54))