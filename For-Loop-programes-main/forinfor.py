#for inside for loop case1
for i in range(1,6):
    for j in range(1,6):
        print(i,j)

#for inside for lopp case2
for i in range(1,6):
    for j in range(1,6):
        print(i,j)
        if j==3:
            break

#for inside for loop case3
for i in range(1,6):
    for j in range(1,6):
        print(i,j)
        if i==3:
            break

#for inside for loop case4
for i in range(1,6):
    if i==3:
        break
    for j in range(1,6):
        print(i,j)

#for inside for loop case5
for i  in range(1,6):
    for j in range(1,6):
        print(i,j)
    if i==3:
        break

#for inside for  loop case6
for i in range(1,6):
    if j==3:
        break
    for j in range(1,6):
        print(i,j)

#for inside for loop case7
for i in range(1,6):
    for j in range(1,6):
        print(i,j)
    if j==5:
        break