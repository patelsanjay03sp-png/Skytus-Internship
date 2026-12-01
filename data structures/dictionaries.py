#Create a dictionary storing student names and marks.
student_marks = {
    "Alice": 85,
    "Bob": 90,
    "Charlie": 78,
    "Diana": 92
}
print("Student Marks Dictionary:", student_marks)

#Add a new key-value pair to an existing dictionary.
student_marks["Eve"] = 88
print("After Adding Student Marks Dictionary:", student_marks)

#Delete a key-value pair from a dictionary.
del student_marks["Charlie"]
print("After Deleting Student Marks Dictionary:", student_marks)

#Merge two dictionaries into one.
additional_marks = {
    "Frank": 80,
    "Grace": 95
}
print("Additional Student Marks Dictionary:", additional_marks)
student_marks.update(additional_marks)
print("Merged Student Marks Dictionary:", student_marks)

#Check if a key exists in a dictionary.
if "Alice" in student_marks:
    print("Alice's marks are:", student_marks["Alice"])

#Count word frequency in a given string using a dictionary.
text = "This is a sample text. This text contains some repeated words."
word_freq = {}
for word in text.split():
    word_freq[word] = word_freq.get(word, 0) + 1
print("Word Frequency Dictionary:", word_freq)

#Find the key with the maximum value in a dictionary.
max_key = max(student_marks, key=student_marks.get)
print("Student with Maximum Marks:", max_key, "-", student_marks[max_key])

#Reverse keys and values in a dictionary.
reversed_dict = {v: k for k, v in student_marks.items()}
print("Reversed Dictionary:", reversed_dict)

#Update the value for a specific key.
student_marks["Alice"] = 95
print("After Updating Alice's Marks:", student_marks)

#Convert a list of tuples into a dictionary.
tuple_list = [("John", 85), ("Jane", 90), ("Mike", 78)]
converted_dict = dict(tuple_list)
print("Converted Dictionary:", converted_dict)