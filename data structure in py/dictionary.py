# # it is used to store * key value pair

# dictionary = {"name":"ajay", "age":22}

# print(dictionary)
# print(dictionary["name"])
# print(dictionary["age"])


# #  is it mutable or  not 
# # yse they are ordered but not in indexx format and it is mutable as well but be prefered it is as immutable

# dictionar = {"name":"ajay", "age":22,"name":"aj","age":22}

# print(dictionar)
# print(dictionar["name"])

# # if concluding this is that 
# #   i say that dict are the keywordd in this andd it store data and values in key value pair that can help to  esily acccess data from sql andd nosql db but it is mutable but we take is is immutable becaudse for accesing the data using keys we need  an proper andd unique values  but if i am diong it mutable duplicate keys should be there andd last and final one will be shown their

# del dictionar["name"]
# print(dictionar)

# # methods

# # keys()
# # values()
# # items()
# # get()



# # shallow_copy = dictionar.copy()  


dicti_1={"name":"ajay","age":21};
dicti_2=dicti_1

print(dicti_1)
print(dicti_2)

dicti_1["name"] = "an"
print(dicti_1)
print(dicti_2)

dicti_2=dicti_1.copy()
dicti_1["name"] = "ajay"
print(dicti_1)
print(dicti_2)


