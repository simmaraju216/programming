# # After prime
# n=int(input())
# i=n+1
# while n<i:
#     for j in range(2,i):
#         if i%j==0:
#             break
#     else:
#         print(i)
#         break
#     i+=1
#
# # Before Prime
#
# n=int(input())
# i=n-1
# while n>i:
#     for j in range(2,i):
#         if i%j==0:
#             break
#     else:
#         print(i)
#         break
#     i-=1

#nearest prime number
# n=int(input())
# dif=0
# dif1=0
# i=n+1
# while n<i:
#     for j in range(2,i):
#         if i%j==0:
#             break
#     else:
#         dif=i-n
#         break
#     i+=1
# j=n-1
# while n>j:
#     for k in range(2,j):
#         if j%k==0:
#             break
#     else:
#         dif1=n-j
#         break
#     j-=1
# if dif==dif1:
#     print(i)
#     print(j)
# elif dif>dif1:
#     print(j)
# else:
#     print(i)



def prime(n):
    for i in range(2,n):
        if n%i==0:
            return False
    else:
        return True
n=int(input())
if n<=0:
    print("Invalid Input")
else:
    if prime(n):
        s=n
        dc=0
        f=False
        while s>0:
            r=s%10
            dc+=1
            s//=10
        c=10**(dc-1)
        while dc>0:
            r=n%c
            crn=r*c+n//c
            if prime(n):
                f=True
            else:
                f=False
            n=crn
            dc=dc-1
        if f==True:
            print("Circular Prime")
        else:
            print('Not a Circular Prime')
    else:
        print('Not a Circular Prime')