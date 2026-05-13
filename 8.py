stident_list=['ram' , 'shyam' , 'sita']

student_marks={'ram':55, 'shyam':44, 'hari':77}

for i in student_marks:
    print (i)
for i in student_marks.keys():
    print (i)
for i in student_marks.values():
    print(i)
for i in student_marks.items():
    print(i)

#qn-1

items=[3,5,7,9,11,13]
items.pop((4))
items.insert(2,11)
items.append(11)
print(items)


#qn-2
first_set ={23, 42, 65, 57, 78, 83, 29}
second_set ={57, 83, 29, 67, 73, 43, 48}
commen_elements = first_set.intersection(second_set)
if commen_elements:
   first_set.difference(second_set)
   print(f'common elements: {commen_elements}')
else:
    print("no common elements found")

#qn-3
first_set = {27, 43, 34}
second_set ={34, 93, 22, 27, 43, 48}
if first_set.issubset(second_set):
    print("first set is a subset of second set")
else:
    print("first set is not a subset of second set")

#qn-4
month ={'jan': 47, 'feb': 52, 'mar': 47, 'apr': 44, 'may': 52, 'jun': 53, 'jul': 54, 'aug': 44, 'sep': 54,}
list[set(month.values())]
print(list[set(month.values())])

#qn-5

sample_list =[87, 45, 41, 65, 94, 41, 99, 94]
a=set(sample_list)
print(tuple(a))

#qn-6
Club_A = {"ram", "hari", "shyam"}
Club_B = {"ram", "gita", "hari"}

common = Club_A & Club_B
print("Common members:", common)

#qn-7
required_tasks = {"Email", "Report", "Meeting"}
completed_tasks = {"Email", "Report", "Meeting", "Call"}

if required_tasks.issubset(completed_tasks):
    print("All required tasks are completed")
else:
    print("Some tasks are missing")

#qn-8
contacts = {
    "Ram": "Kathmandu",
    "Hari": "Pokhara",
    "Sita": "Lalitpur"
}

name = input("Enter name: ")

if name in contacts:
    print("Address:", contacts[name])
else:
    print("Name not found")
#qn-9
shopping_list = {"Milk", "Bread", "Eggs"}
bought = {"Bread", "Eggs"}

remaining = shopping_list - bought
print("Remaining items:", remaining)
#qn-10
Class_list = {"ram": 81, "sita": 90, "laxman": 70}

average = sum(Class_list.values()) / len(Class_list)

print("Average marks:", average)
print("Students scoring above average:")

for student, marks in Class_list.items():
    if marks > average:
        print(student)
#qn-11
Votes = ["Blue", "Red", "Blue", "Green", "Blue"]

vote_count = {}

for vote in Votes:
    vote_count[vote] = vote_count.get(vote, 0) + 1

print(vote_count)

for color, count in vote_count.items():
    if count >= 3:
        print(color, "received 3 or more votes")
#qn-12
Using = {"ram": 2, "Sita": 8}
Girls = {"ram": 2, "Sita": 8}

for name, roll in Using.items():
    if name in Girls:
        print(name, "found")
    else:
        print(name, "missing")
#qn-13
A_company = {
    "name": "Priya",
    "skills": ["java", "SQL"],
    "experience_year": 1
}

required_skill = "Python"

if required_skill in A_company["skills"] and A_company["experience_year"] >= 2:
    print("Eligible")
else:
    print("Not eligible")
#qn-14
Inventory = {
    "apple": 5,
    "banana": 2,
    "grapes": 7
}

item = input("Enter item: ")

if item in Inventory and Inventory[item] > 0:
    print("Allowed")
else:
    print("Item not available")
#qn-15
Simple_dict = {
    "emp1": {"name": "John", "salary": 7500},
    "emp2": {"name": "Emma", "salary": 8000},
    "emp3": {"name": "Shyam", "salary": 500}
}

for emp, details in Simple_dict.items():
    if details["salary"] > 8000:
        print(details["name"])
#qn-16
store1 = {"rice", "oil", "soap", "milk"}
store2 = {"milk", "bread", "rice"}

common_items = store1 & store2

print("Common items:", common_items)