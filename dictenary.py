student_info = { 
    "id1" : {"name": "sara", "class": "A", "subject_integration": "math, english, biology"},
    "id2" : {"name": "david", "class": "A", "subject_integration": "p.e, english, chemisry"},
    "id3" : {"name": "sara", "class": "A", "subject_integration": "math, english, biology"},
    "id3" : {"name": "adam", "class": "A", "subject_integration": "math,english, math"}
}
result = {}
seen_key = []

for student_info, details in student_info.items():
    unique_keys = (details["name"], details["class"], details["subject_integration"])

    if unique_keys not in seen_key:
        seen_key.append(unique_keys)
        result[student_info] = details

for k, v in result.items():
    print(k, ":", v)
