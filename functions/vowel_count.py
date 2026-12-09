def vowel_count(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count

s = input("Enter a string: ")
count = vowel_count(s)
print("Number of vowels in the string:", count)