#########looping statement#########
# we need to use list function to print range values
from asyncore import loop
from poplib import POP3_SSL
from turtledemo.penrose import start

from pygments.lexers.sql import language_re

# print(range(10))
# print(1,10)
# print(1,10,2)
# range(0) it will print values between the range
# range(0.10)
# range(0, 10, 2)
# # 1 is starting point 10 in ending point ans 2 is increment
# print(list(range(10)))
# print(list(range(5,10)))
# print(list(range(5,10,2)))

# print(list(range(10,0,-1)))

# print(list(range(-10,-1,-2)))
# # -10+1=-9

# Loop> a block of statments which can execute multiple time repetatively
# while loop
# for loop
######## in looping statement we need to have 3 points
# initialization  >  where we have to start
# incrementation  > how much increment
# condition  >      when we have to stop

# i=1    # initializtion
# while i<=10: #condtion
#     print(i)  #1 2 3 4 5 6 7 8 9 10
#     i=i+1 #incrementation
# print("done")
# # 123456789 done

#
# i=10
# while i<=11:
#     print(i)
#     i=i+1

# i=10
# while i>=1:
#     print(i) #10
#     i=i-1
# print ("done")

# spaces called indentation
####        for loop     #####
# print 1 to 10 using for l

# for i in range(0,11,2): #### 2 4 6 8 10
#     print(i)
# print 10 to 1 in decending order

# for i in range(10,0,-1):
#     print(i)
# i=1
# while i<=10:
#     print(i)
# #     i=i+1
#
# for i in range(10,0,-1):
#     print(i)


########jumnbning statement#########
# 1. break
# 2. continue

# i=1
# while i<=10:
#     print(i)
#     i=i+1
#
 ## before executing loop if need to stop the loop inbetween we are using Break
# for i in range(1,11):
#     if i==4:
#      break
#     print(i)
# print("done")


########break will break loop at that point#########
# for i in range(1,11):
#     if i==4:
#      continue
#     print(i)
# print("done")

# # continue will skip that value

# for i in range (1,10):
#     if i==4 or i==6 or i==9  or i==8:   #multipe condition used
#      continue
#     print(i)
# for i in range(3,7,2):
#     print(i)


# a=10
# b=200
# c=100
# # n=max(a,b,c)
# # print(n)
# # print("maxiumn number is :",n)
# print(max(a,b,c))

# print(max(100,20,30))
# print (min(100,220,100))

# way of creating string variable
# s="string"
# s='string'
# s=str("welcome")
# s=str('welcome')
# print(type(s))

# creating empty string variables
# name=""
# name=''
# name=str()

# ways of creating string variables
# mutable and immutable
# mutable > can change value of variable
# immutable >cannot change the value of variable

# str1="welcome"
# print(id(str1))
# str1="welcomewelcome"
# print(id(str1))  > hence it is immutable , because we get different ids after print

# how to use + and *
# str="welcome"
# print(str+" "+ "welcome")
# print("Welcome"*2)

# ####### Slicing  #######
# str="welcome"
# # print(str[0:5])
# # print(str[3:4])
# print(str[:4])
# print(str[1:])
# print(str[1:-3])

# ord and chr

# print(ord("A"))
# print(chr(65))

##### max() min() len()
# print(max("abcdefg"))
# print(min("abcdefg"))
# print(len("abcde"))

# in and not in

# 1.create string
# 2.mutable and immutable
# 3.concatenation and *
# 4.ord and chr
# 5.slicing
# 6.max,min and len
# 7.in and not in
# 8.. string comparision

# str="welfome"
# print(str+"  "+ "aadasdf")

# s="welcome"
# print("come" in s)
# print("some" in s)
# print("some" not in s)


########string comparision##########
# print("tin"== "tin")
# print("tan"!="tin")
# print("cR">"B")
# # print (>=)
# print(<)
# print(<=)
# print(>"")

####  string testing true/false
# s="welcomeosisj_dos for i"
# print(s.isdigit())
# print(s.isalnum())
# print(s.isalpha())
# print(s.isidentifier())


#### search sustrings##
# s="welcome"
# print(s.startswith("wel"))
# print(s.endswith("come"))
# print(s.find("come"))
# print(s.find("ksnkjdf"))
# print(s.count("w"))


#####converting string####
# s="Welcome"
# s1=s.capitalize()
# print(s1)
#
# s2=s.upper()
# print(s2)
#
# s3=s.lower()
# print(s3)

# ########reverse string##
# s="welcome"
# # rev_str=s.lower()[::-1]
# # print(rev_str)
# reverse_string=(s[::-1])
# print(s)

##### create list
# list=(1,2,3,4,5,6,7,8,9)
# print(list)

#### access item from list
# list=(10,20,30,40,50,6)
# print(list[0])

# ###range of indedxes
# my_list=["app","ball","cat","nkajskd"]
# my_list[0]="apple"
# print(my_list)

######read the list statement ###
# my_list=["apple","ball","ball1"]
# for i in my_list:
#     print(i)
#####check if item in my list#####

# my_list=["appke","bl","sdfsdfs","sdfsds","asefsdf"]
# if "bl" in my_list:
#  print("yes")
# else :
#     print("no")
#
#
# #####counting number in list
# my_list=["appke","bl","sdfsdfs","sdfsds","asefsdf"]
# print(len(my_list))
#
# ####asdd new item to list
# my_list=["appke","bl","sdfsdfs","sdfsds","asefsdf"]
# # my_list.append("Sdfsdf")
# print(my_list)
# my_list.insert(2 ,"one")
# print(my_list)

######3remive the item form list
#
# my_list=["appke","bl","sdfsdfs","sdfsds","asefsdf"]
# my_list.pop(0)
# print(my_list)
######delete item from list###

# my_list=["appke","bl","sdfsdfs","sdfsds","asefsdf"]
# del my_list[1]
# print(my_list)
# my_list=["appke","bl","sdfsdfs","sdfsds","asefsdf"]
# my_list.clear()
# print(my_list)

######copy list
# a=["appke","bl","sdfsdfs","sdfsds","asefsdf"]
# b=list(a)
# print(a)
# print(b)

# #####tuple
# my_tuple=("aple","appk2","kuhkdufh")
# # my_tuple=list(my_tuple)
# # list(m)
# # print(my_tuple[0:3])
# my_tuple=("aple","appk2","kuhkdufh")
# my_list=list(my_tuple)
# my_list[0]="apple"
# my_tuple=tuple(my_list)
# print(my_list)

        #########set and dictoionary######

####global and local variables , functions,arguments ######
# Functions> simple piece of code ,  we can call at any time
# say add() is function
# 1. function declaration
# 2.callingfucntions
# we have already build in functions which wee used in collections

# this is a user defined functions


####sample 1########
# # def means define function
#
# def myfun():
#     print("hello world")
# myfun()                  ####CALLING FUNCTION

# def myp(name):
#     print("hello",name)
# myp("smith")               ##### passing with single parameters##

######wiultiple paraments/arguments

# def add(a,b):
#     return (a+b)
# result = add(1,2)
# print(result)         ###### output 3

# def add(a,b):
#     return(a/b)
# result=add(10,20)
# print(result)
####another way #####

# def add(a,b):
#     return (a+b)
# print(add(1,2))     ####output 3

# def sum():
#     print()
# print(sum())
# sum(1,2)

# def sum():
#     i=10

# def sum():
#     return
# print(sum())

# def sum(a,b):
#     print(a+b)
# sum(1,2)

# def sum(a,b):
#     return(a+b)
# print(sum(1,2))

#######global and local variable#####
# Global> variables created outside the functions >access anywhere
# local > variables created inside the functions  >access within function

####global variable
##sample1#######
# global_var=20
#
# def func():
#     local_var=10
#     print(local_var)
#     print(global_var)
# func()

# local variable we can access within function
# global can access from both iside and outside function
####sample2#########

# xy=100  #global
#
# def var():
#     xy=200  #local
#     print(xy)
# var()
# # print(xy)
# xy=400
# def var():
#     global xy
#     xy=200  #global
#     print(xy)
# var()
# print(xy)

# ###sample######
# xy=200
# def fun():
#     global xy
#     xy=100
#     print(xy)
# fun()
# print(xy)

# def var():
#     global x
#     x=100
#     print(x)
# var()

# Their are 2 tyoe of argument/parameters we can pass to function

# 1.positional argument
# 2.keyword argument

# def var(i,j):
#     print(i,j)         ####positional arguments
# var(9,90)    ###i=9,j=90


# def var(i=10,j=20):
#     print(i,j)         ######keyword arguments
# var()           ##i=10,j=20

# def var(i,l=99):
#     print(i,l)
# var(9)          ## i=9,l=99     ##### it will take by default
# ########sample#####
# def sum(name,greetmessage):
#     print(greetmessage + ' '  + name)
# sum(name="sunil",greetmessage="hello")
#
# def cool(a,b,c):
#     print(a,b,c)
# cool(10,20,30)

# def cool(a,b,c):
#     print(a,b,c)
# cool(10,20,30)    #valid
# cool(10,20,c=20)  #valid
# # cool(10,b=20,30)  #invalid bcz we positional argument must appear before keyword argument

###largest function#######

# object oriented programing language OOPS
# Session 7

# class
# object
# polymorphism
# inheritence
inhetivsnsv




