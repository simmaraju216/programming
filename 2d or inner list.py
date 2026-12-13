# """"""
# """
# Inner list
# """
l1=[[1,2,3],[4,5,6],[7,8,9]]
print(l1[0][0])
print(l1[0][1])
print(l1[0][2])
print(l1[1][1])
"""--------dynmic input----------"""
r=4
c=3
l=[]
for i in range(r):
    arr=list(map(int,input().split()))
    l.append(arr)
for i in range(r):
    for j in range(c):
        print(l[i][j],end=' ')
    print()

"""-------------------------"""

n=[[1,2,3],[4,5,6],[7,8,9]]
for i in range(len(n)):
    for j in range(len(n[i])):
        print(n[i][j],end=" ")
    print()
"""--------or------------------"""
l=[[1,2,3],[4,5,6],[7,8,9]]
for i in l:
    for j in i:
        print(j,end=' ')
    print()

"""-----------Highest Value---------"""
n=[[1,2,3],[4,15,6],[7,8,9]]
h=float("-inf")
for i in range(len(n)):
    for j in range(len(n[i])):
        if n[i][j]>h:
            h=n[i][j]
print(h)

"""------Lowest value-----------"""
l1=[[100,22,3],[4,50,6],[7,80,9]]
l=float('inf')
for i in range(len(l1)):
    for j in range(len(l1[i])):
        if l1[i][j]<l:
            l=l1[i][j]
print(l)

"""---------Every inner list sum----------"""
l1=[[100,22,3],[4,50,6],[7,80,9]]
for i in range(len(l1)):
    s = 0
    for j in range(len(l1[i])):
            s=s+l1[i][j]
    print(s)
"""----prime------"""
def prim(n):
    if n==1:
        return False
    else:
        for i in range(2,n):
            if n%i==0:
                return False
        else:
            return True
l1=[[100,22,3],[4,50,6],[7,80,9]]
for i in range(len(l1)):
    for j in range(len(l1[i])):
        if prim(l1[i][j]):
            print(l1[i][j])


"""----------search for an element--------"""
n=[[1,2,3],[4,5,6],[7,8,9]]
t=9
f=False
for i in range(len(n)):
    for j in range(len(n[i])):
        if n[i][j]==t:
            f=True
if f:
    print("found")
else:
    print("not")

"""-------second highest-------------"""
n=[[1,2,3],[4,15,6],[7,8,9]]
h=float("-inf")
sh=h
for i in range(len(n)):
    for j in range(len(n[i])):
        if n[i][j]>h:
            sh = h
            h=n[i][j]
        elif n[i][j]>sh:
            sh=n[i][j]
print(sh)


"""------sum of 2d list-------"""
l1=[[100,22,3],[4,50,6],[7,80,9]]
s=0
for i in range(len(l1)):
    for j in range(len(l1[i])):
            s=s+l1[i][j]
print(s)

"""-----------Avg of odd-----"""
l1=[[100,22,3],[4,50,6],[7,80,9]]
os=0
oc=0
for i in range(len(l1)):
    for j in range(len(l1[i])):
        if l1[i][j]%2!=0:
            oc+=1
            os=os+l1[i][j]
print(os//oc)

"""---7 sum of both diagonals-----"""
"""
1st diagonal
13 20 30
40 50 60   ---->13,50,90
70 80 90
"""
r=3
l=[]
for i in range(r):
    arr=list(map(int,input().split()))
    l.append(arr)
print(l)
s=0
for i in range(r):
    s+=l[i][i]
print(s)

"""----biggest num in 1st diagonal----"""
"""
13 20 30
40 50 60 ---->13,50,90
70 80 90
"""
r=3
l=[]
for i in range(r):
    arr=list(map(int,input().split()))
    l.append(arr)
print(l)
h=float('-inf')
for i in range(r):
    if l[i][i]>h:
        h=l[i][i]
print(h)

"""-------2nd diagonal---"""
"""
13 20 30
40 50 60  ---->30,50,70
70 80 90
"""
r=3
l=[]
for i in range(r):
    arr=list(map(int,input().split()))
    l.append(arr)
print(l)
s=0
for i in range(r):
    s+=l[i][r-i-1]
print(s)

"""----biggest num in 2nd diagonal----"""
"""
13 20 30
40 50 60  ---->30,50,70
70 80 90
"""
r=3
l=[]
for i in range(r):
    arr=list(map(int,input().split()))
    l.append(arr)
print(l)
h=float('-inf')
for i in range(r):
    if l[i][r-i-1]>h:
        h=l[i][r-i-1]
print(h)

"""-------identity matrix- or not -----------"""
# """
# 1 0 0
# 0 1 0
# 0 0 1
# """
r=3
c=3
l=[]
c1=0
for i in range(r):
    arr=list(map(int,input().split()))
    l.append(arr)
print(l)
for i in range(r):
    for j in range(c):
        if i==j and l[i][j]==1:
            c1+=1
        elif i!=j and l[i][j]==0:
            c1+=1
if c1==r*c:
    print("identity matrix")
else:
    print('not identity')


""""""
"""
7 0 0
0 7 0
0 0 7
"""
r=3
c=3
l=[]
for i in range(r):
    arr=list(map(int,input().split()))
    l.append(arr)
print(l)
c1,k=0,l[0][0]
for i in range(r):
    for j in range(c):
        if i==j and l[i][j]==k:
            c1+=1
        elif i!=j and l[i][j]==0:
            c1+=1
if c1==r*c:
    print(k,"is identity matrix")
else:
    print('not identity')
#
"""----column wise-----"""
"""
1 2 3
4 5 6
7 8 9
[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
1 4 7 
2 5 8 
3 6 9 
"""
r=3
c=3
l=[]
for i in range(r):
    arr=list(map(int,input().split()))
    l.append(arr)
print(l)
for i in range(c):
    for j in range(r):
        print(l[j][i],end=' ')
    print()


"""---Bubble sort----"""

def bubble_sort(l):
    for i in range(1,len(l)):
        swap=False
        for j in range(len(l)-i):
            if l[j]>l[j+1]:
                swap=True
                l[j],l[j+1]=l[j+1],l[j]
        if swap==False:
            break
    print("Sorted list :",l)

l=list(map(int,input())).split()
bubble_sort(l)

"""---selection sort---"""
def selection_sort(l):
    for i in range(len(l)):
        inx = i
        for j in range(i+1,len(l)):
            if l[inx] > l[j]:
                inx=j
            l[inx],l[i]=l[i],l[inx]
    print("Sorted list :",l)
l=list(map(int,input())).split()
selection_sort(l)

"""---insertion sort---"""
