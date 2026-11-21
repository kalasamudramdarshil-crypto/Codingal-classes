student_data = {
"id1":{"Name": "Darshil", "Class": "5", "subjects": "English, Math, Physics"},
"id2":{"Name": "Jack", "Class": "2", "subjects": "Art, Handwriting, Social"},
"id3":{"Name": "Sam", "Class": "10", "subjects": "Physics, Chemistry, Math"},
}

result = {}
seen_key = []

for student_id, details in student_data.items():
    unique_key  =  (details["Name"], details["Class"], details["subjects"])

    if unique_key not in seen_key:
        seen_key.append(unique_key)
        result[student_id] = details


for a,b in result.items():
    print(a,":",b)

