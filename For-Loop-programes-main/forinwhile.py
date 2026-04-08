#for inside while loop case1
i=1
while i<6:
    for j in range(1,6):
        print(i,j)
    i+=1

#for inside while loop case2
i=1
while i<6:
    for j in range(1,6):
        print(i,j)

    if j==3:
        break
    i+=1

#for inside while loop case4
i=1
while i<6:
    for j in range(1,6):
        print(i,j)
    if i==3:
        break
    i+=1

#for inside while loop case4
i=1
while i<6:
    if i==3:
        break
    for j in range(1,6):
        print(i,j)
    i+=1

#for inside while loop case5
i=1
while i<6:
    for j in range(1,6):
        print(i,j)
    if i==3:
        break
    i+=1

#for inside while loop case6
i=1
while i<6:
    if j==3:
        break
    for j in range(1,6):
        print(i,j)
    i+=1

#for inside while loop case7
i=1
while i<6:
    for j in range(1,6):
        print(i,j)
    if j==5:
        break
    i+=1


