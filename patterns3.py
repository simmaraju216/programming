"""
    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1

"""
# n = int(input())
# if n < 0:
#     print("Given Input is Negative")
# elif n == 0:
#     print("Invalid Input")
# else:
#     for i in range(1, n + 1):
#         m = 1
#         # Print leading spaces
#         for j in range(n - i):
#             print(end=' ')
#         # Print Pascal's Triangle values
#         for j in range(1, i + 1):
#             print(m, end=' ')
#             m = m * (i - j) // j
#         print()

"""
   1
  212
 32123
4321234
"""
#
# n=int(input())
# if n==0:
#     print("Oh! I got Zero(0)")
# else:
#     n=abs(n)
#     for i in range(1,n+1):
#         for j in range(n-i):
#             print(end=' ')
#         for j in range(i,0,-1):
#             print(j,end='')
#         for j in range(2,i+1):
#             print(j,end='')
#         print()

"""
5
454
34543
2345432
123454321
"""
# n=int(input())
# if n<=0:
#     print("Invalid Input")
# else:
#     for i in range(1,n+1):
#         for j in range(n-i+1,n+1):
#             print(j,end='')
#         for j in range(n-1,n-i,-1):
#             print(j,end='')
#         print()

"""
                             1  
                           2   2  
                         3   3   3  
                       4   4   4   4  
                     5   5   5   5   5  
                   6   6   6   6   6   6  
                 7   7   7   7   7   7   7  
               8   8   8   8   8   8   8   8  
             9   9   9   9   9   9   9   9   9  
          10  10  10  10  10  10  10  10  10  10  
        11  11  11  11  11  11  11  11  11  11  11  
      12  12  12  12  12  12  12  12  12  12  12  12  
    13  13  13  13  13  13  13  13  13  13  13  13  13  
  14  14  14  14  14  14  14  14  14  14  14  14  14  14  
15  15  15  15  15  15  15  15  15  15  15  15  15  15  15  
  14  14  14  14  14  14  14  14  14  14  14  14  14  14  
    13  13  13  13  13  13  13  13  13  13  13  13  13  
      12  12  12  12  12  12  12  12  12  12  12  12  
        11  11  11  11  11  11  11  11  11  11  11  
          10  10  10  10  10  10  10  10  10  10  
             9   9   9   9   9   9   9   9   9  
               8   8   8   8   8   8   8   8  
                 7   7   7   7   7   7   7  
                   6   6   6   6   6   6  
                     5   5   5   5   5  
                       4   4   4   4  
                         3   3   3  
                           2   2  
                             1  
"""

n = int(input())

if n <= 0:
    print("Invalid Input")
else:
    s = 1
    if n >= 10:
        s = 2

    # Upper half
    for i in range(1, n + 1):
        print(" " * (s * (n - i)), end="")
        for j in range(1, i + 1):
            if n >= 10 and i <= 9:
                print(f" {i}", end="  ")
            elif n >= 10:
                print(i, end="  ")
            else:
                print(i, end=" ")
        print()

    # Lower half
    for i in range(n - 1, 0, -1):
        print(" " * (s * (n - i)), end="")
        for j in range(1, i + 1):
            if n >= 10 and i <= 9:
                print(f" {i}", end="  ")
            elif n >= 10:
                print(i, end="  ")
            else:
                print(i, end=" ")
        print()
