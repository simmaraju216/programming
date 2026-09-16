""""""
# n=int(input())
# a,b=0,1
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(a,end=' ')
#         c=a+b
#         a=b
#         b=c
#     print()
"""__________________column wis febonacci______"""
# def nfeb(n):
#     a,b=0,1
#     fc=0
#     l=[]
#     total = n * (n + 1) // 2
#     while fc<total:
#         l.append(a)
#         e=a+b
#         a=b
#         b=e
#         fc+=1
#     return l
# n=int(input())
# k=nfeb(n)
# for i in range(n):
#     c=i
#     for j in range(i+1):
#         print(k[c],end=' ')
#         c=c+n-j-1
#     print()
"""__________________column wise prime__________________"""
# def prim(n):
#     total = n * (n + 1) // 2
#     l=[]
#     c=0
#     i=2
#     while c<total:
#         for j in range(2,i):
#             if i%j==0:
#                 break
#         else:
#             l.append(i)
#             c+=1
#         i+=1
#     return l
# n=int(input())
# k=prim(n)
# for i in range(n):
#     c=i
#     for j in range(i+1):
#         print(k[c],end=' ')
#         c=c+n-j-1
#     print()

"""___________________row wise prime_______________"""
# def prim(n):
#     total = n * (n + 1) // 2
#     l=[]
#     c=0
#     i=2
#     while c<total:
#         for j in range(2,i):
#             if i%j==0:
#                 break
#         else:
#             l.append(i)
#             c+=1
#         i+=1
#     return l
# n=int(input())
# k=prim(n)
# ind=0
# for i in range(n):
#     for j in range(i+1):
#         print(k[ind],end=' ')
#         ind+=1
#     print()
""" ____________________________________"""
#
# s = "CVCORP"
# s1 = s[::-1]
# n = len(s)
# for i in range(n):
#     for j in range(n-i):
#         print(s[j], end="")
#     if i > 0:
#         for j in range(2*i-1):
#             print(" ", end="")
#     st = i
#     if i == 0:
#         st = 1
#     for j in range(st, n):
#         print(s1[j], end="")
#     print()
# for i in range(n-2,-1,-1):
#     for j in range(n-i):
#         print(s[j], end="")
#     if i > 0:
#         for j in range(2*i-1):
#             print(" ", end="")
#     st = i
#     if i == 0:
#         st = 1
#     for j in range(st, n):
#         print(s1[j], end="")
#     print()
#
"""
# CVCORPROCVC
# CVCOR ROCVC
# CVCO   OCVC
# CVC     CVC
# CV       VC
# C         C
# CV       VC
# CVC     CVC
# CVCO   OCVC
# CVCOR ROCVC
# CVCORPROCVC
"""

n=int(input())
c=1
for i in range(1,n+1):
    if i%2==0:
        d=c+n-1
    for j in range(1,n+1):
        if i%2==1:
            if c<10:
                print(f' {c}',end=' ')
            else:
                print(c,end=' ')
            c+=1
        else:
            if d<10:
                print(f' {d}', end=' ')
            else:
                print(d,end=' ')
            d=d-1
            c+=1
    print()
