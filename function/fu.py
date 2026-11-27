
# # # def checkEvenOdd(num):
# # #     if(num % 2 == 0):
# # #         return "The number is even."
# # #     else:
# # #         return "The number is odd."

# # # a= int(input("Enter a number: "))
# # # print(checkEvenOdd(a))


























# # def factorial(num):
# #     factorial = 1
# #     if(num == 0 or num == 1):
# #         print("factorial of a number is : 1")

# #     else:
# #         for i in range(1,num+1):
# #             factorial *= i
# #         print(f"factorial of a  number {num} is :{factorial}")

# # factorial(5)

# # def fact(num):
# #     if(num == 0 or num == 1):
# #         return 1
# #     else:
# #         return num * fact(num-1)

# # print(fact(5))


# # #  multi paramete in a  single paramertter **

# # def addd(*num):
# #     sum = 0
# #     for i in num:
# #         sum += i
# #     return sum

# # print(addd(1,2,3,4,5))

# # def ans(**num):
# #     for key, value in num.items():
# #         print(f"{key} : {value}"
# #               )

# # ans(a=1,b=2,c=3,d=4,e=5 
# #     )





























# def temp(temperature , unit):
#     if(unit == 'C' or unit == 'c'):
#         print(f"temprature is {temperature} deg celcius")
#         fareheit = temperature+32*(9/5);
#         print(f"that temp in farenheit is {fareheit} ")

#     elif(unit == 'F' or unit == 'f'):
#         print(f"temprature is {temperature} deg farenheit")
#         celcuis = temperature-32*(5/9);
#         print("that temp in farenheit is ",celcuis)

#     else:
#         print("invaalid unit")


# temp(40,'f')



text = "madam"

def is_palindrome(text):
    if text == text[::-1]:
        return True
    else:
        return False

print(is_palindrome(text))


