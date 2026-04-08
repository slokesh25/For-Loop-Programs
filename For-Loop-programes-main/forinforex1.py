#write a  program to print the prime number in a given range
#steps
#1. extract each and every number from the given range
#2. check extracted number is prime or not
#3. print the number if it is prime

#loop steps
#outer loop is for and inner loop is also for
#1. nested loop condition
#2. outer loop is for loop (with range)(it also use by while loop)
#3. inner loop is also for loop (with rnage) (it is also use by while loop)
#4. outer loop is running completely
#5. check the number is prime or not
#6. break inner loop if extracted number is not a prime
#7. else print the number

ll=int(input())
ul=int(input())
for n in range(ll,ul):
    if n>1:
        for i in range(2,n//2+1):
            if n%i==0:
                break
        else:
            print(n)
