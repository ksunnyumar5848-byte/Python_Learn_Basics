# i revioues the python  list, tupes, dictonary , oops 


frouts=["apple","banana","orange","mango","lichi"]

print(frouts)
print(frouts[0]," ",frouts[4])

for index in range(len(frouts)):
    print(f"{index}  and its value : {frouts[index]}")

for index ,item in enumerate(frouts):
    print(f"int the frouts index : {index} and its value : {item}")

# the thrid way of the traver in the loop how can solve the problem wiht the iteravtion 

index=0
for frout in frouts:
    print(frout)
    index=index+1


# slicing in the list  

print(frouts[-2])

# dictnoary 

result_way={
    "name":str,
    "age":int,
    "roll_number":float,
    "Address":str
}

print(result_way)
print(f"structure type : {type(result_way)}")


result_way["name"]="sunny RAJa"
result_way["age"]=20
result_way["roll_number"]=154
result_way["Address"]="Hazaribag"

print(result_way)
print(result_way["age"])

myitem=[item for item in frouts]

print(myitem)


mytupes=("hello" ,"bolo",20)

text,text_2,marks=mytupes

print(text)
print(marks)