from datetime import date

date1 = date(2026, 1, 1)
date2 = date(2026, 12, 18)

difference = date2 - date1

print("First Date : ", date1)
print("Second Date : ", date2)
print("Difference in Days : ", difference.days)