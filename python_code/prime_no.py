n=7
if n==1 or n==0:
    print('not_possible')
else:
    flag=0
    for i in range(2,n):
        if n%i==0:
            flag=1
            break
    if flag==0:
        print('prime_no')
    else:
        print('no_prime')


m=2
n=15
while m<=n:
    flag=0
    for i in range(2,m):
        if m%i==0:
            flag=1
            break
    if flag==0:
        print(m)
    m+=1