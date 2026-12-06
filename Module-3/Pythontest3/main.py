grade_book = {
    "Ahan": 76,
    "Rohan": 88,
    "Mira": 94,
    "Kabir": 63 
}

total_grades = 0
for score in grade_book.values():
    total_grades = score

class_average = total_grades / (grade_book)
print("Class Average: {class_average:.2f}")

top_student = max(grade_book, key=grade_book.get)
bottom_student = min(grade_book, key=grade_book.get)

print("Top Scorer: {top_student} ({grade-book[top_student]})")
print("Bottom Scorer: {bottom_student} ({grade_book[bottom_student]})")

search_name = input("Enter the students name")
result = grade_book.get(search_name)
