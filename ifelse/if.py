
# # # age = int(input("Enter your age: "))

# # # # if(age >= 18):
# # # #     print("You are eligible to vote.")
# # # # else:
# # # #     print("You are not eligible to vote.")

# # # # nested

# # # if(age >= 10):
# # #     print("You are eligible to vote.")

# # # elif(age > 18 and age <= 20):
# # #     print("You are not eligible to vote.")

# # # else:
# # #     print("You are not eligible to vote.............")
















# # # num = int(input("Enter a number: "))

# # # if(num %2 == 0):
# # #     print("The number is even.")
# # # else:
# # #     print("The number is odd.")


















# # n1=int(input("Enter first number: "))
# # n2=int(input("Enter second number: "))
# # n3=int(input("Enter third number: "))

# # if(n1>n2 and n1>n3):
# #     print("n1 is the greatest")
# # elif(n1<n2 and n2>n3):
# #     print("n2 greatest")
# # else:
# #     print("n4 is greatest")















# # 












# #  it uses the iteration over a series of numbers*****


# for i in range(0,6):
#     print(i)














n = int(input("Enter a number: "))
for i in range(2,n+1):
    for j in range(2,i):
        if(i%j==0):
            break
    else:
        print(i) 
        