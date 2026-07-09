studentname = input("Enter your name:")
englishmarks = int(input("Enter your english marks:"))
mathsmarks = int(input("Enter your maths marks:"))
sciencemarks = int(input("Enter your science marks:"))

print("student name:", studentname)
totalmarks = englishmarks + mathsmarks + sciencemarks
print(totalmarks)
percentage = (totalmarks / 300)*100
print(percentage)
if percentage >= 90:
    print("Grade: A")
elif percentage <75 and percentage >89:
    print("Grade: B")
elif percentage <74 and percentage >50:
    print("Grade: C")
elif percentage<=49:
    print("fail....")