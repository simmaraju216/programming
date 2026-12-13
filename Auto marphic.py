# def automarph(a):
#     sq=a*a
#     dc=len(str(a))
#     p=10**(dc)
#     c=0
#     while c==0:
#         r=sq%p
#         if r==a:
#             print('automorphic')
#         else:
#             print('not automarphic')
#         c+=1
# a=int(input())
# automarph(a)

#
""""""
"""
***
 sub arrays whose sum is equal to given key value.
 Constraints :
  Resultant Sub-Arrays should contain atleast two elements. 
  Input:       2 3 1 5

                     6
output: 
  2 3 1
    1 5
    
"""
# l = list(map(int, input().split()))
# key = int(input())
#
# f = False
#
# for i in range(len(l)):
#     s = 0
#     for j in range(i, len(l)):
#         s += l[j]
#
#         if s == key and len(l[i:j+1]) >= 2:
#             for k in range(i, j + 1):
#                 print(l[k], end=' ')
#             print()
#             f = True
# if not f:
#     print("No Sub Arrays Found")

"""
rotations(anti clockwise) 
"""
# l=list(map(int,input().split()))
# for i in range(len(l)):
#     print(*l)
#     l=l[1:len(l)]+[l[0]]
#

"""
clockwise
"""
# l=list(map(int,input().split()))
# for i in range(len(l)):
#     print(*l)
#     l=[l[len(l)-1]]+l[:len(l)-1]

"""
(list) Keith Number

Input 1 :   14

Ouput 1 :  Keith Number

Explanation :1 + 4 =5
             4 +5 = 9
             5 + 9 = 14. which is equal to given number. So 14 is Keith Number.
"""
# n=int(input())
# s=str(n)
# if len(s)>=2:
#     l=[]
#     for i in s:
#         l.append(int(i))
#     f=True
#     while True:
#         sum=0
#         for i in l:
#             sum+=i
#         if sum==n:
#             print("Keith Number")
#             break
#         elif sum>n:
#             f=False
#             break
#         l=l[1:len(l)]+[sum]
#     if f==False:
#         print("Not a Keith Number")
# else:
#     print("Invalid Input")


"""
.Write a program to print First Negative value in every window of size key?
  12 -1 -7 8 -15 30 16 28
                     3
                     
output:
 -1 -1 -7 -15 -15
"""
#
# l=list(map(int,input().split()))
# key=int(input())
# if key<=0 or key>len(l):
#     print("Invalid Key Value")
# else:
#     f=0
#     for i in range(len(l)):
#         c=0
#         for j in range(i,len(l)):
#             if c==0:
#                 k=l[i:i+key]
#                 for nve in k:
#                     if nve<0:
#                         f=1
#                         print(nve,end=' ')
#                         break
#
#             c+=1
#     if f==0:
#         print("No Numbers")
"""
or
"""
#
# l = list(map(int, input().split()))
# key = int(input())
#
# if key <= 0 or key > len(l):
#     print("Invalid Key Value")
# else:
#     f = 0
#
#     for i in range(len(l) - key + 1):
#         k = l[i:i + key]
#
#         for nve in k:
#             if nve < 0:
#                 f = 1
#                 print(nve, end=' ')
#                 break
#
#     if f == 0:
#         print("No Numbers")

"""
Write a program to print all possible substrings of length K from a given string.

The substrings must be printed in the same order they appear in the string, separated by space.

Input :     First line contains a string 
                Second line contains an integer K

Output :    Print all substrings of length K

a1b2c3
 2
"""


# s = input()
# key = int(input())
#
# if key <= 0:
#     print("Invalid Length")
# elif key > len(s):
#     print("Substring not possible")
# else:
#     for i in range(len(s) - key + 1):
#         print(s[i:i + key])
"""
 American keyboard:

the first row consists of the characters "qwertyuiop",
the second row consists of the characters "asdfghjkl", and
the third row consists of the characters "zxcvbnm".
If no words found then print []
"""

# words = input().split()
#
# row1 = "qwertyuiop"
# row2 = "asdfghjkl"
# row3 = "zxcvbnm"
#
# result = []
#
# for word in words:
#     w = word.lower()
#     c1 = 0
#     c2 = 0
#     c3 = 0
#
#     for ch in w:
#         if ch in row1:
#             c1 += 1
#         if ch in row2:
#             c2 += 1
#         if ch in row3:
#             c3 += 1
#
#     if c1 == len(w) or c2 == len(w) or c3 == len(w):
#         result.append(word)
#
# if len(result) == 0:
#     print("[]")
# else:
#     print(*result)

"""

"""
# s="py-123thon456pro-7"
# l=[]
# r=""
# sum=0
# for i in s:
#     if i.isdigit() or i=='-':
#         r+=i
#     elif r!="" and r!='-':
#         l.append(r)
#         sum+=int(r)
#         r=""
# if r!="" and r!='-':
#         l.append(r)
#         sum+=int(r)
# if len(l)==0:
#     print("no num")
# else:
#     t="+".join(l)
#     t=t.replace("+-","-")
#     print(f'{t}={sum}')

l=[1,2,3,4]
for i in range(len(l)):
    s=0
    for j in range(i,len(l)):
        s+=l[j]
        for k in range(i,j+1):# print(l[i:j+1])
            print(l[k],end=' ')
        print("--",s)