# a=float(input()) #1
# grms=a*1000
# print(f"grms:{grms:.0f}")

# n=int(input())  #2
# f=n*9/5+32
# print(f"celcies {n} if equls to {f:.2f} f")
#
# a=int(input()) #3
# b=int(input())
# c=int(input())
# if a>b and a>c:
#     print(a)
# elif b>c:
#     print(b)
# else:
#     print(c)

# a=int(input()) #4
# if a>=100 and a<=1000:
#     if a&1==0:
#         print(a,"is even")
#     else:
#         print(a,'is odd')
#     if a&1==0:
#             print('a%3 reminder is',a%3)
#     else:
#             print(a%2,'is reminder a%2')
# else:
#     print("wrong num is",a)

# a=int(input()) #5
# if a>=0 and a<=100:
#     if a>90 and a<=100:
#         print("super smart")
#     elif a>80 and a<=90:
#         print("smart")
#     elif a>70 and a<=80:
#         print("smart enough")
#     elif a>60 and a<=70:
#         print("just smart")
#     elif a>35 and a<=60:
#         print("no smart")
#     else:
#         print('dump')
# else:
#     print("invalid input")

# a=int(input()) #6
# b=int(input())
# c=input()
# if c == '+':
#     print(a + b)
# if c == '-':
#     print(a - b)
# if c == '*':
#     print(a * b)
# if c == '/':
#     print(a / b)
# if c == '//':
#     print(a // b)
# if c == '%':
#     print(a % b)
# if c == '**':
#     print(a ** b)

#print(('cvcorp\n')*33) #7


# for i in range(250,551): #8
#     if i%11==0:
#         print(i)

# s=0
# for i in range(56,154):#9
#     s+=i
# print(s)

# for i in range(700,901):  #10
#     if i&1==0:
# #         print(i)
# a=10
# s=0
# for i in range(1,a+1):
#     if i%2==0:
#         s+=i
# print(s)
def fun1(*a,**items):
    return a,items
k=fun1(1,2,3,4,5,6,a=20,b=30,c=40)
print(k)
