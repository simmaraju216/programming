# s="Raju"
# print(len(s))
#
# for i in s:
#     print(ord(i))
#
# s1=s.upper()
# print(s1)
#
# s2=s.lower()
# print(s2)
#
# s3="Python is a scripting language"
# s4=s3.replace(" ","_")
# print(s4)
#
# s5="12345"
# print(s5.isdigit())
#
# print(s5.isalpha())
#
# print(s5.isalnum())
#
# print(s.isalnum())
""""""
"""-------------valid aadhar--------------------"""
# n=input()
# if (len(n)==12) or len(n)==14:
#     if (len(n)==12):
#         if n.isdigit():
#             print("Valid Aadhar")
#     else:
#         if (n[4].isspace()) and (n[9].isspace()):
#             if n[:4].isdigit() and n[5:9].isdigit() and n[10:].isdigit():
#                 print("valid Aadhar")
#             else:
#                 print("Invalid number")
#         else:
#             print("Invalid number")
# else:
#     print("Invalid number")

"""______or _______________"""
# n=input().replace(" ","")
# if len(n)==12:
#     if n.isdigit():
#         print("Valid aadhar")
#     else:
#         print("Invalid aadhar")
# else:
#     print("Invalid aadhar")

"""____________________________________"""
# def rev(s):
#     r=""
#     for i in s:
#         r=i+r
#     return r
# s1="python pro gramming"
# l=s1.split()
# for i in l:
#     print(rev(i),end=' ')
"""---------------------------------------------------"""


"""---------------------------------------"""

"""valid pan"""

# n='EDCPB5135G'
# if len(n)!=10:
#     print("Invalid PanCard Number")
# else:
#     c=0
#     for i in range(len(n)):
#         if ((i>=0 and i<=2) or i==4 or i==9) and n[i].isupper():
#             c+=1
#         elif i==3 and (n[i] in ("PCAFHT")):
#             c+=1
#         elif (i>=5 and i<=8) and n[i].isdigit():
#             c+=1
#         else:
#             break
#     if c==len(n):
#         print("valid PanCard Number")
#     else:
#         print("Invalid PanCard Number")
#
#
"""-----------valid email-------------"""
# s=input()
# b=True
# if (len(s)>=15 and len(s)<=25) and s.find("@")!=-1 and s.rfind(".")!=-1:
#     a=s[:s.find("@")]
#     if (not (a[0].isalpha() and a[len(a)-1].isalnum())):
#         b=False
#     for i in a:
#         if (not (i.isalnum() or i=="." or i=="_")):
#             b=False
#             break
#     d=s[s.find("@")+1:s.rfind(".")]
#     if (not d.isalnum()):
#         b=False
#     c=s[s.rfind(".")+1:]
#     if (not c.isalpha()):
#         b=False
#     if b:
#         print("Valid")
#     else:
#         print("Invalid")
# else:
#     print("Invalid")

"""-----------valid pass------"""
# n=input()
# p=input()
# u=s=sp=num=False
# space=True
# if len(p)==8 and p[0].isupper():
#     for i in range(len(p)):
#         if p[i].isupper():
#             u=True
#         if p[i].islower():
#             s=True
#         if p[i].isdigit():
#             num=True
#         if p[i]!="":
#              sp=True
#         else:
#             space=False
#             break
#     if u and s and sp and num and space and(n.lower() not in p.lower()):
#         print("Valid Password")
#     else:
#         print("Not a Valid Password")
# else:
#     print("Not a Valid Password")

# s="py-123thon456pro-7"
# k=''
# l=[]
# sum=0
# for i in s:
#     if i.isdigit() or i=='-':
#         k+=i
#     elif k!='' and k!='-':
#         l.append(k)
#         sum+=int(k)
#         k=''
# if k != '' and k != '-':
#     l.append(k)
#     sum += int(k)
# if len(l)==0:
#     print("no num")
# else:
#     t="+".join(l)
#     t=t.replace("+-","-")
#     print(f'{t}={sum}')
"""------or--------------"""
# import re
# s="py-123thon456pro"
# n = re.findall(r'-?\d+', s)
# sum=0
# if not n:
#     print("No Numbers Found")
# else:
#     t="+".join(n)
#     t=t.replace("+-","+")
#     print(t,end='')
#     for i in n:
#         sum+=int(i)
#     print(f"={sum}")
"""---or this-else part """
# else:
#     nums = []
#     for i in n:
#         nums.append(int(i))
#     res = n[0]
#     for i in n[1:]:
#         if i[0]=="-":
#             res += "-" + i[1:]
#         else:
#             res += "+" + i
#
#     print(res, "=", sum(nums))
"""
count of a each and every character in a given String
ex=Cvcvorp Institute
C 2
v 2
o 1
r 1
p 1
I 2
n 1
s 1
t 3
u 1
e 1
"""
# s=input().replace(" ","")
# for i in range(len(s)):
#     c=0
#     for j in range(0,i):
#         if s[i].lower()==s[j].lower():
#             c+=1
#     if c==0:
#         print(s[i],s.lower().count(s[i].lower()))

"""---All substrings of a string----"""
"""
Java
J
Ja
Jav
Java
a
av
ava
v
va
a

"""
# s=input().replace(" ","")
# for i in range(len(s)):
#     for j in range(i+1,len(s)+1):
#         print(s[i:j])


"""
Anagrams  --o(nlogn)
"""
# s=input().lower().replace(" ","")
# t=input().lower().replace(" ","")
# if len(s)!=len(t):
#     print(False)
# elif sorted(s)==sorted(t):
#     print(True)
# else:
#     print(False)


def are_Anagram(s,p):
    if len(s)!=len(p):
        return False
    else:
        dic={}
        for i in s:
            if i in dic:
                dic[i] += 1
            else:
                dic[i] = 1
        for i in p:
            if i in dic:
                dic[i] -= 1
            else:
                dic[i] = -1
        for i in dic.values():
            if i !=0:
                return False
        return True
s = "listen"
p = "silent"
print(are_Anagram(s,p))

def are_Anagram(s,p):
    if len(s)!=len(p):
        return False
    else:
        lt=[0]*26
        for i in s:
            lt[ord(i)-97]+=1
        for i in p:
            lt[ord(i) - 97]-= 1
        for i in range(26):
            if lt[i]!=0:
                return False
        return True
s = "listen"
p = "silent"
print(are_Anagram(s,p))

def fun(s):
    dic={}
    for i in s:
        if i in dic:
            dic[i]+=1
        else:
            dic[i]=1
    for i in s:
        if dic[i]!=0:
            print(f"{i}->{dic[i]}")
            dic[i]=0
s="programming"
fun(s)

"""

"""

s = input()
k = int(input())

if k <= 0:
    print("Invalid Length")
elif k > len(s):
    print("Substring not possible")
else:
    for i in range(len(s) - k + 1):
        print(s[i:i + k])
