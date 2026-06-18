# def odd_even_check(y):
#     if y%2==0:
#         print(f"y is a even number")
#     else:
#         print("odd")
# x=int(input("Enter the value of x"))
# odd_even_check(x)

#
# def add(a,b):
#     return a+b
# # print(add(4,6))
# sum=add(4,6)
#
# print("\n\n\n",sum)



# multi parameter:

# def show_details(name,age,country):
#     print(f"hello I am {name}, I am {age} years old and I live in {country}")
#
#
# show_details("ram",78,"Nepal")
# show_details("hari",55,"Nepal")




# name=input("Enter your name")
# def show_name():
#     print(f"My name is {name}")
# show_name()




# def show_name(y):
#     print(f"My name is {y}")
# name=input("Enter your name:")
# show_name(name)


# def odd_even_check(x):
#     if x%2==0:
#         print(f"{x} is and even number")
#     else:
#         print(f" {x} is an odd number")
#
# y=int(input("Enter the number:"))
# odd_even_check(y)


# def show_details(name, age, country):
#     print(f"Hello! My name is {name}, I am {age} years young, i am from {country}")
# show_details("Prakash", 29, "Nepal")
#


#
# def show_details(name, age, country="Nepal"):       #default parameter
#     print(f"Hello! My name is {name}, I am {age} years young, i am from {country}")
# show_details("Prakash", 29, "USA")  #Python will show the argument value.


# def show_details(name, age, country="Nepal"):       #default parameter
#     print(f"Hello! My name is {name}, I am {age} years young, i am from {country}")
# show_details("Prakash", 29)  #Python will show the default parameter if argument is not passed

#
# def show_details(name,country="Nepal", age):       #default parameter should be written at last
#     print(f"Hello! My name is {name}, I am {age} years young, i am from {country}")
# show_details("Prakash", 29, "USA")  #Python will show the argument value.

# Positional Arguments

# def show_details(name, age, country):
#     print(f"Hello! My name is {name}, I am {age} years young, i am from {country}")
# show_details(29, "Prakash", "Nepal")    #This is positional argument. It's output will read the position of parameter.


# Keyword Arguments
# def show_details(name, age, country):
#     print(f"Hello! My name is {name}, I am {age} years young, i am from {country}")
# show_details(age=29,name="Prakash", country="Nepal") #This is keyword argument. It doesn't depend on the position of parameter.
