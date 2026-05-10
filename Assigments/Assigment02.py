#Q1

# salary = int(input("Enter your salary:"))

# if(salary <= 30000):
#     print("final tax on your salary is:")
#     tax = salary*5/100
#     print(tax)
# elif(salary > 30000 and 70000 < salary):
#     print("final tax on your salary is:")
#     tax1 = salary*15/100
#     print(tax1)
# elif(salary >= 70000):
#     print("final tax on your salary is:")
#     tax = salary*25/100
#     print(tax)



#Q2
# def even_num(a,b):
#     print("Even numbers between num1 and num2 are:")
#     for i in range(a,b+1):
#         if(i%2 == 0):
#             print(i)

# num1 = int(input("enter num1:"))
# num2 = int(input("enter num2:"))

# even_num(num1,num2)

#Q3


# def digit(num):
#     rev = 0
#     while num > 0:
#         rem = num % 10
#         rev = rev * 10 + rem
#         num = num // 10

#     while (rev > 0):
#         digit = rev % 10
#         print(int(digit))
#         rev = rev//10

# number  = int(input("enter the number:"))
# digit(number)

#Q4
# def countdigit(num):
#     count = 0
#     while num > 0:
#         digit = num % 10
#         count += 1
#         num = num//10
#     print("count of digit is:",count)


# number = int(input("enter the number"))
# countdigit(number)

#Q5
# def sumdigit(num):
#     sum = 0
#     while num > 0:
#         digit = num % 10
#         sum += digit
#         num = num//10
#     print("sum of digit is:",sum)


# number = int(input("enter the number"))
# sumdigit(number)



#Q6
# for i in range(1,100+1):
#     if (i%3 == 0 and i%5 == 0):
#         print(i)

#Q7
# while True:
#     user_input = input("Enter a value: ")

#     if user_input.lower() == "quit":
#         print("Program stopped")
#         break

#     n = int(user_input)

#     if n > 0:
#         print(f"{n} is positive")
#     elif n < 0:
#         print(f"{n} is negative")
#     else:
#         print("Number is zero")

#Q8
# def calculator(a, b, operation):

#     if operation == "+":
#         print("Addition =", a + b)

#     elif operation == "-":
#         print("Subtraction =", a - b)

#     elif operation == "*":
#         print("Multiplication =", a * b)

#     elif operation == "/":
#         print("Division =", a / b)

#     else:
#         print("Invalid operation")


# calculator(10, 5, "+")
# calculator(10, 5, "-")
# calculator(10, 5, "*")
# calculator(10, 5, "/")

#Q9

# def is_prime(num):
#     for i in range(2,num):
#         if num%i == 0:
#             print("not prime")
#             return  #return to stop the function after finding a factor
        
#     print("prime")

# num = int(input("enter the num:"))
# is_prime(num)

#Q10
while True:
    num = int(input("enter the number:"))
    snum = 10
    if num == snum:
        print("correct")
        break
    elif num > snum:
        print("Too high")
    elif num < snum:
        print("Too Low")