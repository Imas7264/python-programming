import os

os.mkdir("MyFolder")
f = open("MyFolder/test.txt", 'w')
f.write("Hello, Python!")
f.close()

f=open("MyFolder/test.txt", 'r')
text = f.read()
print(text)
f.close()

f=open("MyFolder/test.txt", 'a')
f.write("\nThis is a new line added")
f.close()

os.rename("MyFolder/test.txt", "Myfolder/test.txt")

fe=os.path.exists("Myfolder/new_test")
if(fe):
 print("File found")
else:
 print("File not found!!!")