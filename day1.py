#1
courses = ["MA103", "ES115", "ES112", "ES101", "HS191"]

print(courses[0])
print(courses[4])
courses.append("BS192")
print(len(courses))

#2
i = 1
for course in courses:
    print(f"{i}. {course}")
    i += 1

#3
deadline1 = {
    "name": "Quiz 1", 
    "course": "MA103", 
    "due": "2027-01-20"
}
print(f"{deadline1["name"]} for {deadline1["course"]} is due on {deadline1["due"]}")

#4
def get_due(d):
    return d["due"]

    
deadlines = [{
    "name": "Assignment", 
    "course": "HS191", 
    "due": "2027-01-24"
},
{
    "name": "Code", 
    "course": "ES112", 
    "due": "2027-01-12"
},
{
    "name": "Lab report", 
    "course": "BS192", 
    "due": "2027-01-08"
}]
sorted_deadlines = sorted(deadlines, key=get_due)

for deadline in sorted_deadlines:
    print(f"{deadline["name"]} for {deadline["course"]} is due on {deadline["due"]}")

#5
def show_deadline(d):
    return f"{d["name"]} for {d["course"]} is due on {d["due"]}"
print(show_deadline(deadline1))

for deadline in sorted_deadlines:
    print(show_deadline(deadline))