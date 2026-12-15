#1
from datetime import date
t = date.today()
print(t)

#2
d = date.fromisoformat("2027-01-20")
print(d)

#3
later = max(t, d)
earlier = min(t, d)
print((later - earlier).days)

#4
def days_left(deadline):
    due = date.fromisoformat(deadline["due"])
    return (due - date.today()).days

deadline1 = {
    "name": "Quiz 1", 
    "course": "MA103", 
    "due": "2027-01-20"
}

print(days_left(deadline1))

#5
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
    print(f"{deadline["name"]} for {deadline["course"]} is due on {deadline["due"]} ({days_left(deadline)} days left)")