n=int(input())
if n>1:
    for i in range(2,n//2+1):
        if n%i==0:
            print('N is not prime number')
            break
    else:
        print('N is prime number')
else:
    print('N is not prime number')
