#read

file = open("input.txt", "r")
file.read("input.txt", "r")
content = file.read()
print(content)

#modify
modified_content = content.upper()


try:
    file = open("input.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found.")