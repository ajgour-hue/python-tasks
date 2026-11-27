
# # file handling means to read data from a file and write data to a file

# # open() function is used to open a file
# # read() function is used to read data from a file
# # write() function is used to write data to a file

# # r means read only
# # w means write only
# # a means append only
# # r+ means read and write
# # a+ means append and write
# # w+ means write and read

# # f = open("example.txt", "r")
# # print(f.read())   


# # f = open("example.txt", "w")
# # f.write("Hello, World!")

# # with is used to open a file and close it automatically
# # with open("example.txt", "w") as f:
# #     f.write("Hello, World!")  

# f= open('example.txt','r')
# print(f.read())


# f=open('example.txt' , 'w')
# f.write(" fkh fkg dfkjg dfjkghf dfkjg dfgk dfkjhgdf ")


# f=open('example.txt' , 'a')
# f.write("/n fkh fkg dfkjg dfjkghf dfkjg dfgk dfkjhgdf ")



















# i want to add ddata in a file using fille handlinh methods in a form of list and then we traverse tha list using with commadd as  ddata using withwrites() function

lines = ['FIRSTONE \n', 'second \n']

with open('example.txt' , 'w') as data:
    data.writelines(lines)

