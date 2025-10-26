#exercises
#PART A JSON
#1. Create a python dictionary containing student details(name, age, marks)
# and, write this data to a json file named studetn json

students_data = '{"name": "Anmol", "age": 21, "makrs": 42}'

students_json = json.loads(students_data)
print(students_json)
print(type(students_json))
# ####{'name': 'Anmol', 'age': 21, 'makrs': 42}
# #####<class 'dict'>
#done

# 2 read data back and print only students with marks>70


with open(r"D:\Data analysis toolkit\practices\students.txt", "r") as file:
    lines = file.readlines()


for line in lines:
    name, marks = line.strip().split(",")
    marks = int(marks)

    
    if marks > 70:
        print(f"Name: {name}, Marks: {marks}")
        
        ####Name: ali, Marks: 76
# Name: zahid, Marks: 87
# Name: sara, Marks: 98
###done

# 3 convert json file content to json string and print it
import json

with open("data.json", "r") as file:
    data = json.load(file)  

json_string = json.dumps(data, indent=4)

print(json_string)

### {
#     "name": "Anmol",
#     "age": 21,
#     "hobbies": [
#         "reading books",
#         "coding"
#     ]
# }
#done


##part B. 1. write a csv file named products.csv with cOLUMNS :ID,name, price, quantity.
##write a python program that:
##reads the csv file


##calculates total value of all products(price x quantity)
##prints products with price greater than 500
