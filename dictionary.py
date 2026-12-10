d = {"name":"nik", "age":20}
d ["city"] = "ny"
print(d)

d ["age"] = 25
print(d)

d = {"a":1, "b":2, "c":3}
result = list(d.items())
print(result)

d = {"a":1,"b":2,"c":3}
print(len(d))

d={"name":"nik","age":20}
print(d.get("salary"))

d={"name":"rahul",
   "marks":{
       "math":90,
       "science":85
    }
   }
print(d["marks"]["science"])
d["marks"]["math"]=85
print(d)
d["marks"] ["english"]=88
print(d)
del d["marks"]["english"]
print(d)



