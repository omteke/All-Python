# f = open("sample.txt" , "r")
f = open("sample.txt" , "w")

# data = f.read()
# print(data)
# print(type(data))

data = f.write("om teke")
print(data)

f.close()