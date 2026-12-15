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