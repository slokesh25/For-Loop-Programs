#write a  program to print the armstrong number in a given range
#steps
#1. extract each and every number from the given range
#2. check extracted number is armstrong number or not
#3. print the number if it is armstrong

#loop steps
#outer loop is for and inner loop is while
#1. nested loop condition
#2. outer loop is for loop (with range)(it also use by while loop)
#3. inner loop is while loop
#4. outer loop is running completely
#5. inner loop is running completely
#6. check the number is armstrong or not
#7. print the number n if it is armstrong number

#program

ll=int(input())
ul=int(input())
for n in range(ll,ul+1):
    dummy=n
    summ=0
    l=len(str(n))
    while dummy>0:
        rem=dummy%10
        dummy//=10
        summ+=rem**l
    if summ==n:
        print(n)


