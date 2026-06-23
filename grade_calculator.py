#!/usr/bin/env python
# coding: utf-8

# In[1]:


def calculate_grade(marks):
    if marks >= 90:
        return "A", "Excellent! Keep shining! 🌟"
    elif marks >= 80:
        return "B", "Very Good! Keep it up! 👍"
    elif marks >= 70:
        return "C", "Good work! You can do even better! 😊"
    elif marks >= 60:
        return "D", "Keep practicing and never give up! 💪"
    else:
        return "F", "Don't worry, work harder and try again! 📚"

name = input("Enter student name: ")

while True:
    try:
        marks = int(input("Enter marks (0-100): "))

        if 0 <= marks <= 100:
            break
        else:
            print("Marks must be between 0 and 100.")

    except ValueError:
        print("Please enter a valid number.")

grade, message = calculate_grade(marks)

print("\n📊 RESULT FOR", name.upper())
print("Marks:", marks, "/100")
print("Grade:", grade)
print("Message:", message)


# In[2]:
def calculate_grade(marks):
    if marks >= 90:
        return "A", "Excellent! Keep shining! 🌟"
    elif marks >= 80:
        return "B", "Very Good! Keep it up! 👍"
    elif marks >= 70:
        return "C", "Good work! You can do even better! 😊"
    elif marks >= 60:
        return "D", "Keep practicing and never give up! 💪"
    else:
        return "F", "Don't worry, work harder and try again! 📚"

name = input("Enter student name: ")

while True:
    try:
        marks = int(input("Enter marks (0-100): "))

        if 0 <= marks <= 100:
            break
        else:
            print("Marks must be between 0 and 100.")

    except ValueError:
        print("Please enter a valid number.")

grade, message = calculate_grade(marks)

print("\n📊 RESULT FOR", name.upper())
print("Marks:", marks, "/100")
print("Grade:", grade)
print("Message:", message)







