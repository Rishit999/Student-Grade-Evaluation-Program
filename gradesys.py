mark1 = int(input("Enter the marks for subject 1 :"))
mark2 = int(input("Enter the marks for subject 2 :"))
mark3 = int(input("Enter the marks for subject 3 :"))
mark4 = int(input("Enter the marks for subject 4 :"))
mark5 = int(input("Enter the marks for subject 5 :"))

avg = (mark1 + mark2 + mark3 + mark4 + mark5)/5

print(f"Average Marks: {avg}")

if avg >= 90:
    print("Grade = A")
elif avg >= 75:
    print("Grade = B")
elif avg >= 60:
    print("Grade = C")
elif avg >= 50:
    print("Grade = D")
else:
    print("Grade = Fail")
