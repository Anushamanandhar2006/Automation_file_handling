f=open("demo.txt")
print(f.read())
f.close()

with open("demo.txt","a") as f:
    f.write("this is my append method for file")
    
# existing file ma vako lai hatayer tala jey xa tei add garxa
with open("demo.txt","w") as f:
    f.write("this is my write method for file")