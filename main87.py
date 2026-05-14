# import json

# data = [
#     {
#         'name': 'Bob',
#         'status': True,
#         'scores': [4, 3, 5, 5, 3]
#     },
#     {
#      'name': 'Maria',
#      'status': False,
#      'scores': [3, 4, 3, 5, 3]
#     }
# ]

# with open('students.json', 'w')

import json

json_string = """
{
  "name": "Ivan",
  "age": 21,
  "is_student": true
}
"""

students = json.loads(json_string)

print(students)
print(type(students))

student = {
       'name': 'Bob',
       'status': True,
       'scores': [4, 4, 3, 2 ,3]
   }

s_out = json.dumps(students, indent=4)
print(s_out)
print(type(s_out))