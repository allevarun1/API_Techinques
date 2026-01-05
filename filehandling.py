with open("example.txt","w") as f:
    f.write("Python file handling\n")

with open("example.txt" ,"a") as f:
    f.erite("Easy and poewerful\n")

with open("example.txt" , "r") as f:
    print(f.read())
# create & write to a File
file = open("student.txt","w")
file.write("Name:varun\n")
file.close()

#Append to a file
file = open("student.txt","a")
file.write("Grade: A\n")
file.close()

print("Data appended")

