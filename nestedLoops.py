""" 
nested ifs : it means if statements inside if statements


What is nested loop

When we write loops insde another loop, we call it nested loop
"""

# for i in range(1, 4): # 1, 2, 3
#     for j in range(1, 4): # 1, 2, 3
#         print(i, j)
    

""" 
for i in range(1,4) : 1, 2, 3

i = 1
    j = 1 (1 1)
    j = 2 (1 2)
    j = 3 (1 3)

i = 2
    j = 1 (2 1)
    j = 2 (2 2)
    j = 3 (2 3)

i = 3
    j = 1 (3 1)
    j = 2 (3 2)
    j = 3 (3 3)
"""


""" 
* * * 
* * *  
* * * 
"""
# for i in range(3):
#     for j in range(5):
#         print("*", end=" ")
#     print()

# for i in range(3):
#     for j in range(3):
#         print("*", end=" ") # * * *
#     print()



# for i in range(5):
#     for j in range(i+1):
#         print("*", end="")
#     print()

"""
Dry Run : 

for i in range(3) : 0, 1, 2

i = 0
    for j in range(1) : 0
    j = 0

i = 1
    for j in range(2) : 0, 1
    j = 0
    j = 1

i = 2
    for j in range(3): 0, 1, 2
    j = 0
    j = 1
    j = 2

Output :
*
**
***
"""


# for i in range(1, 4):
#     for j in range(1, 7):
#         print("Hello")

# How many times will this loop run?
# i = 1, 2, 3       | 3 Times
# j = 1,2,3,4,5,6   | 6 Times
# 6 + 6 + 6 = 18 Times


# for row in range(5):
#     for column in range(row*2):
#         print(f"Row {row}, column {column}")

""" 
row : 0, 1, 2, 3, 4

row = 0
    column = 0
    # End
# End

row = 1
    column = 0, 1
    # 2 Times

row = 2
    column = 0, 1, 2, 3
    # 4 Times

row = 3
    column = 0, 1, 2, 3, 4, 5
    # 6 Times

row = 4
    column = 0, 1, 2, 3, 4, 5, 6, 7
    # 8 Times

# 2 + 4 + 6 + 8 
"""




""" 
*****
****
***
**
*
"""

""" 
    * # i = 1, j = 1
   ** # i = 2, j = 1, 2
  *** # i = 3, j = 1, 2, 3
 **** # i = 4, j = 1, 2, 3, 4
*****
"""



""" 
*****
 ****
  ***
   **
    *
"""

""" 
* * * * *
  * * * *
    * * *
      * *
        *
"""

"""
    *
   * *
  * * *
 * * * *
* * * * *
"""


"""
* * * * *
 * * * *
  * * *
   * *
    *
"""


"""
    *
   * *
  * * *
 * * * *
* * * * *
 * * * *
  * * *
   * *
    *
"""


"""
* * * * *
*       *
*       *
*       *
* * * * *
"""

""" 
* * * * * * * * * *
*                 *
*                 *
* * * * * * * * * *

n and m
"""

""" 
*
* *
*   *
*     *
* * * * *
"""

""" 
    *
   * *
  *   *
 *     *
* * * * *
"""

""" 
    * 
   * * 
  *   * 
 *     * 
*       * 
 *     * 
  *   * 
   * * 
    * 

"""


"""
n = 3
# (n * (n-i)) - i
i = 0 : (3 * 3) - 0 = 9
i = 1 : (3 * 2) - 1 = 5


*         * 
* *     * * 
* * * * * * 
* *     * *
*         *
"""




# ------------------------------------


"""
1 1 1 1
2 2 2 2
3 3 3 3
4 4 4 4
5 5 5 5
"""

"""
1 2 3 4
1 2 3 4
1 2 3 4
1 2 3 4
"""


"""
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
"""



""" 
1
2 2
3 3 3
4 4 4 4
5 5 5 5 5
"""


"""
1 2 3 4 5
1 2 3 4
1 2 3
1 2
1
"""


""" 
5 5 5 5 5
4 4 4 4
3 3 3
2 2
1
"""


""" 
Floyd's Triangle Problem
1
2 3
4 5 6
7 8 9 10
11 12 13 14 15
"""


"""
1
2 1
3 2 1
4 3 2 1
5 4 3 2 1
"""


"""
    1
   1 2
  1 2 3
 1 2 3 4
1 2 3 4 5
"""


"""
    1
   121
  12321
 1234321
123454321
"""

# ------------------------------------

# Two-Number-Sum | Two Sum

""" 
nums = [1, 2, 3, 4, 5]

target = 7

indexes i and j which satisfy this rule nums[i] + nums[j] = target
indexes should be different and return any combination

indices     0   1   2   3   4
           -------------------
nums        1   2   3   4   5

pairs = (2, 5)
pairs = (3, 4)
"""

# ------------------------------------

# list1 = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# for i in range(len(list1)): # 0, 1, 2
#     for j in range(len(list1[i])): # 0, 1, 2
#         print("Item :", list1[i][j])

""" 
1 2 3
4 5 6
7 8 9
"""

"""
Item : 1
Item : 2
Item : 3
Item : 4
....
Item : 9
"""


