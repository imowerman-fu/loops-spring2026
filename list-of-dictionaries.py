students = [
    {"name" : "Alice", "state" : "Alabama", "gender" : "female"},
    {"name" : "Bob", "state" : "Alaska", "gender" : "male"},
    {"name" : "Charlie", "gender" : "male" , "state" : "Arizona"} ,
    {"name" : "Colin",  "state" : "Connecticut" , "gender" : None}
]

for x in students:
    print(x["name"] ,  x["gender"] ,x["state"], sep=", ")