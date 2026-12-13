# find index of an element in a list.
l=list(map(int,input().split()))
n=int(input())
if n in l:
    c=l.count(n)
    k=0
    for i in range(c):
       k=l.index(n,k)
       print(k,end=' ')
       k+=1
else:
      print("No Element Found")

"""
Input 2 : 7 5 8 2 5 4 25 8 54 8 15

               8

Output 2 : 2 7 9


"""
# Third highest number in a list.
l=list(map(int,input().split()))
h1=float("-inf")
h2=h1
h3=h2
for i in l:
    if i==h1 or i==h2 or i==h3:
        continue
    if h1<i:
        h3=h2
        h2=h1
        h1=i
    elif h2<i:
        h3=h2
        h2=i
    elif h3<i:
        h3=i
print(h3)

"""
 find nth highest element in a list.
"""
l=list(map(int,input().split()))
l.sort()
n=int(input())
if n>=len(l) or n<1:
    print("Invalid Input")
else:
    for i in range(n-1):
        l.remove(max(l))
    print(max(l))
"""
Input  : 7 5 8 2 5 4 25 8 54 8 15

               4

Output  : 8
"""

"""
 HCF of given list.
"""
l=list(map(int,input().split()))
s=min(l)
for i in range(s,0,-1):
    c=0
    for j in l:
        if j%i==0:
            c+=1
    if c==len(l):
        print(i)
        break

"""
 LCM of given list
"""
l = list(map(int, input().split()))
h = max(l)
k = h
while True:
    c = 0
    for i in l:
        if h % i == 0:
            c += 1
    if c == len(l):
        print(h)
        break
    h = h + k

l=[2,2,2,3,6,9,4,9,6,3,5,7,2,1]
for i in range(len(l)):
    c=0
    for j in range(len(l)):
        if l[i]==l[j]:
            c+=1
    print(l[i],"--",c)
#
"""
2 -- 4
2 -- 4
2 -- 4
3 -- 2
6 -- 2
9 -- 2
4 -- 1
9 -- 2
6 -- 2
3 -- 2
5 -- 1
7 -- 1
2 -- 4
1 -- 1
"""


l=[2,2,2,3,6,9,4,9,6,3,5,7,2,1]
for i in range(len(l)):
    c=0
    for j in range(len(l)):
        if l[i]==l[j]:
            c+=1
    if c==1:
        print(l[i],"--",c)
""""
op:
4 -- 1
5 -- 1
7 -- 1
1 -- 1
"""
l=[2,2,2,3,6,9,4,9,6,3,5,7,2,1]
for i in range(len(l)):
    c=0
    for j in range(0,i):
        if l[i]==l[j]:
            c+=1
    print(l[i],"--",c)
"""
2 -- 0
2 -- 1
2 -- 2
3 -- 0
6 -- 0
9 -- 0
4 -- 0
9 -- 1
6 -- 1
3 -- 1
5 -- 0
7 -- 0
2 -- 3
1 -- 0
"""
"""
Find frequency array Elements without repetition of elements.
"""

l=[2,2,2,3,6,9,4,9,6,3,5,7,2,1]
for i in range(len(l)):
    c=0
    for j in range(0,i):
        if l[i]==l[j]:
            c+=1
    if c==0:
        print(l[i],"--",l.count(l[i]))

"""
2 -- 4
3 -- 2
6 -- 2
9 -- 2
4 -- 1
5 -- 1
7 -- 1
1 -- 1
"""
l=[2,2,2,3,6,9,4,9,6,3,5,7,2,1]
k=2
for i in range(len(l)):
    c=0
    for j in range(0,i):
        if l[i]==l[j]:
            c+=1
    if c==0 and l.count(l[i])==k:
        print(l[i])

"""
3
6
9
"""

l=[2,2,2,3,6,9,4,9,6,3,5,7,2,1]
for i in range(len(l)):
    c=0
    for j in range(0,i):
        if l[i]==l[j]:
            c+=1
    if c==0 :
        if l.count(l[i])>1:
            print(l[i],"--",l.count(l[i]))
"""
2 -- 4
3 -- 2
6 -- 2
9 -- 2
"""
"""Most Repeated Number in A Array"""
l=[2,2,2,3,6,9,4,9,6,3,5,7,2,1,1,1,1,1]
ele=f=0
for i in range(len(l)):
    c=0
    for j in range(0,i):
        if l[i]==l[j]:
            c+=1
    if c==0:
        if l.count(l[i])>f:
            f=l.count(l[i])
            ele=l[i]
print("element",ele)

"""
2
"""
"""________________sublist_____________________"""
l=[1,2,3,4]
for i in range(len(l)):
    for j in range(i,len(l)):
        for k in range(i,j+1):# print(l[i:j+1])
            print(l[k],end=' ')
        print()

"""
1 
1 2 
1 2 3 
1 2 3 4 
2 
2 3 
2 3 4 
3 
3 4 
4 
"""

l=[1,2,3,4]
for i in range(len(l)):
    s=0
    for j in range(i,len(l)):
        s+=l[j]
        for k in range(i,j+1):# print(l[i:j+1])
            print(l[k],end=' ')
        print("--",s)
"""-------------or------------"""
l=[1,2,3,4]
for i in range(len(l)):
    for j in range(i,len(l)):
        s = 0
        for k in range(i,j+1):
            s+=l[k]# print(l[i:j+1])
            print(l[k],end=' ')
        print("--",s)
"""
1 -- 1
1 2 -- 3
1 2 3 -- 6
1 2 3 4 -- 10
2 -- 2
2 3 -- 5
2 3 4 -- 9
3 -- 3
3 4 -- 7
4 -- 4
"""
"""_______Sum of the values up to given index____________"""
l=list(map(int,input().split()))
k=int(input())
s=len(l)
if k>=0 and k<s:
    a=l[:k+1]
    print(sum(a))
elif -s<=k and k<=-1:
    a=l[-1:k-1:-1]
    print(sum(a))
else:
    print("Invalid Index Value")

"""
10 14 5 12 30 34
-3
76

"""

"""Find the index of an element in the"""
"""
k=l.index(n,k)
where n-->finding value
      k -->starting index
ip     
10 14 5 12 30 34 12

12
op
3 6 
"""
l=list(map(int,input().split()))
n=int(input())
if n in l:
    c=l.count(n)
    k=0
    for i in range(c):
       k=l.index(n,k)
       print(k,end=' ')
       k+=1
else:
      print("No Element Found")

"""-Find Third Highest Number In The-"""
l=list(map(int,input().split()))
h1=float("-inf")
h2=h1
h3=h2
for i in l:
    if i==h1 or i==h2 or i==h3:
        continue
    if h1<i:
        h3=h2
        h2=h1
        h1=i
    elif h2<i:
        h3=h2
        h2=i
    elif h3<i:
        h3=i
print(h3)

"""
 Find nth Highest Element In The List
"""
#
l=list(map(int,input().split()))
l.sort()
n=int(input())
if n>=len(l) or n<1:
    print("Invalid Input")
else:
    for i in range(n-1):
        l.remove(max(l))
    print(max(l))

"""
Find the HCF of given array element
"""
l = list(map(int, input().split()))
s = min(l)
for i in range(s, 0, -1):
    c = 0
    for j in l:
        if j % i == 0:
            c += 1
    if c == len(l):
        print(i)
        break
"""
Find the LCM of given list element
"""
l=list(map(int,input().split()))
h=max(l)
k=h
while True:
    c=0
    for i in l:
        if h%i==0:
            c+=1
    if c==len(l):
        print(h)
        break
    h=h+k


"""
Binary search
"""
l=list(map(int,input().split()))
k=int(input())
s=0
e=len(l)-1
l.sort()
f=False
while(s<=e):
    mid=(s+e)//2
    if l[mid]==k:
        f=True
        break
    elif l[mid]<k:
        s=mid+1
    else:
        e=mid-1
if f==True:
    print("Found")
else:
    print("Not Found")

"""
***
 sub arrays whose sum is equal to given key value.
 Constraints :
  Resultant Sub-Arrays should contain atleast two elements. 
"""
l = list(map(int, input().split()))
key = int(input())

f = False

for i in range(len(l)):
    s = 0
    for j in range(i, len(l)):
        s += l[j]

        if s == key and j - i + 1 >= 2:
            for k in range(i, j + 1):
                print(l[k], end=' ')
            print()
            f = True
if not f:
    print("No Sub Arrays Found")

