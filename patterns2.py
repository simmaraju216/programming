"""
1*2*3*4*5
6*7*8*9*10
11*12*13*14*15
16*17*18*19*20
21*22*23*24*25

"""
#
# r=int(input())
# c=int(input())
# if r<=0 and c<=0:
#     print('Invalid Row and Column Values')
# elif r<=0:
#     print('Invalid Row Value')
# elif c<=0:
#     print('Invalid Column Value')
# else:
#     n=1
#     for i in range(1,r+1):
#         for j in range(1,c+1):
#             if j>1:
#                 print('*',end='')
#             print(n,end='')
#             n+=1
#         print()


"""
-i -> loop st-n
-j-> loop st -n

55  54  53  52  51

45  44  43  42  41

35  34  33  32  31

25  24  23  22  21

15  14  13  12  11

5 5 5 5 5
5 4 4 4 4
5 4 3 3 3
5 4 3 2 2
5 4 3 2 1

here i>=j ----> print i
     j>i -----print j
"""
# n=int(input())

# for i in range(n,0,-1):
#     for j in range(n,0,-1):
#         if i>=j:
#             print(i,end=' ')
#         else:
#             print(j,end=' ')
#     print()
"""
1 0 1 0 1 0
0 1 0 1 0 1
1 0 1 0 1 0
0 1 0 1 0 1
1 0 1 0 1 0
0 1 0 1 0 1
"""
# if n%2==0:
#     for i in range(n,0,-1):
#         for j in range(n,0,-1):
#             if (i+j)%2==0:
#                 print(1,end=' ')
#             else:
#                 print(0,end=' ')
#         print()
"""_____________________________________________________________________________"""
"""
+i -> loop st-1
+j-> loop st -1
11  12  13  14  15 

21  22  23  24  25 

31  32  33  34  35 

41  42  43  44  45 

51  52  53  54  55 


for i in range(1,n+1):
    for j in range(1,n+1):
        print(i,j,end=' ')
    print()
    
    
"""


"""
+i -> loop st-1
-j-> loop st -n

15 14 13 12 11 
25 24 23 22 21 
35 34 33 32 31 
45 44 43 42 41 
55 54 53 52 51 

for i in range(1,n+1):
    for j in range(n,0,-1):
        print(i,j,end=' ')
    print()
    
    
1 1 1 1 1 
1 1 1 2 2 
1 1 3 3 3 
1 4 4 4 4 
5 5 5 5 5 

"""
# for i in range(1,n+1):
#     for j in range(n,0,-1):
#         if i>=j:
#             print(i,end=' ')
#         else:
#             print(1,end=' ')
#     print()


""" ______________Right angel Trangles_____________"""

"""
10 10 10 10 10 
8 8 8 8 
6 6 6 
4 4 
2 
"""
# n=int(input())
# if n<=0:
#     print('Invalid Input')
# else:
#     for i in range(2*(n),0,-2):
#         for j in range(1,(i//2)+1):
#             print(i,end=' ')
#         print()

"""
*****
 ****
  ***
   **
    *
"""
# n=int(input())
#
# for i in range(n,0,-1):
#     for j in range(n-i):
#         print(end=' ')
#     for j in range(1,i+1):
#         print("*",end='')
#     print()

"""
2 
3 5 
6 8 10 
11 13 15 17 
18 20 22 24 26 

"""
# n=int(input())
# c=2
# f=0
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(c,end=' ')
#         c+=2
#     c-=1
#     print()

"""
1 2 3 4 5 6 
5 4 3 2 1 
1 2 3 4 
3 2 1 
1 2 
1 
"""

# n=int(input())
# if n<=0:
#     print('Invalid Input')
# else:
#     for i in range(n,0,-2):
#         for j in range(1,i+1):
#             print(j,end=' ')
#         print()
#         if i-1>0:
#             for j in range(i-1,0,-1):
#                 print(j,end=' ')
#         print()

"""
            G 
          G F 
        G F E 
      G F E D 
    G F E D C 
  G F E D C B 
G F E D C B A 
"""
# n=int(input())
# if n<=0:
#     print('Invalid Input')
# elif n>=1 and n<=26:
#     c=64+n
#     for i in range(1,n+1):
#         for j in range(n-i):
#             print(end='  ')
#         for j in range(1,i+1):
#             print(chr(c),end=' ')
#             c-=1
#         c+=i
#         print()
# else:
#     print('Invalid Row Value')

"""
1 
1 2 
1 2 3 
1 2 3 5 
1 2 3 5 8 
1 2 3 5 8 13
"""

# n=int(input())
# if n==0:
#     print('Invalid Input')
# else:
#     n=abs(n)
#     for i in range(1,n+1):
#         a,b=1,2
#         for j in range(1,i+1):
#             if j==1:
#                 print(j,end=" ")
#             elif j==2:
#                 print(j,end=' ')
#             else:
#                 c=a+b
#                 print(c,end=' ')
#                 a=b
#                 b=c
#         print()


"""
1
3*2
4*5*6
10*9*8*7
11*12*13*14*15
"""
#
# n=int(input())
# if n==0:
#     print('Invalid Input')
# else:
#     n=abs(n)
#     c=0
#     for i in range(1,n+1):
#         if i%2==0:
#             d=c+i
#         for j in range(1,i+1):
#             c+=1
#             if i%2==1:
#                 print(c,end='')
#             else:
#                 print(d,end='')
#                 d=d-1
#             if j!=i:
#                 print("*",end='')
#         print()
"""
10 10 10 10 10 
8 8 8 8 
6 6 6 
4 4 
2 
"""

n=int(input())
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(i*2,end=' ')
    print()