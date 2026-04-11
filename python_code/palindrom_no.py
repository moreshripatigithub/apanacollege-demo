# n=123
# temp=n
# res=0
# while n!=0:
#     ld=n%10
#     n=n//10
#     res=res*10+ld
# if temp==res:
#     print('palindrom')
# else:
#     print('not')


## print plaindrom no from 

for i in range(11,50):
    if str(i) ==  str(i)[::-1]:
        print(i)



st = 'shri'
a = st.lower()
b =st[::-1]
if a == b:
    print('palindrom')
else:
    print('no_palindrom')