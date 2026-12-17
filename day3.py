#1
import json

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

with open ("deadlines.json", "w") as f:
    json.dump(deadlines, f, indent = 2)

#2
# [
#   {
#     "name": "Assignment",
#     "course": "HS191",
#     "due": "2027-01-24"
#   },
#   {
#     "name": "Code",
#     "course": "ES112",
#     "due": "2027-01-12"
#   },
#   {
#     "name": "Lab report",
#     "course": "BS192",
#     "due": "2027-01-08"
#   }
# ]

#3
with open("deadlines.json", "r") as f:
    loaded = json.load(f)
print(loaded)

#4
def load_deadlines():
    try:
        with open("deadlines.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
#5
def save_deadlines(deadlines):
    with open("deadlines.json", "w") as f:
        json.dump(deadlines, f, indent = 2)