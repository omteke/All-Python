info = [
    ("Alice", "maths"),
    ("Bob", "science"),
    ("Charlie", "english"),
    ("Alice", "science"),
    ("Bob", "english"),
    ("Charlie", "maths")
]

# for tup in info:
#    # print(tup[0])
#     print(tup[1])

unique_courses = set()

for tup in info:
   # print(tup[0])
    unique_courses.add(tup[1])
print(unique_courses)

# print("Student enrolled in english:")
# for tup in info:
#     if(tup[1] == "english"):
#         print(tup[0])

for name,course in info:
    if (course == "english"):
        print(name)



dict = {}

for name,course in info:
    if(dict.get(name) == None):
        dict.update({name: set()})
        dict[name].add(course)
    else:
        dict[name].add(course)

print(dict)


# for name,courses in info:
#     if(dict.get(name) == None):
#         dict.update({name: set()})
#         dict[name].add(course)
#     else:
#         dict[name].add(course)