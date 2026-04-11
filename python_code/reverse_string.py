# st = 'shri'
# res=''
# for i in st:
#     res = i+res
# print(res)


# def rev(s):
#     a = [i for i in s if i.isalpha()]
#     res=[]
#     for i in s:
#         if i.isalpha():
#             res.append(a.pop())
#         else:
#             res.append(i)
#     return ''.join(res)

# aa = '3EW$'

# print(rev(aa))


## reverse the no
n=123
res=0
while n!=0:
    ld=n%10
    n=n//10
    res=res*10+ld
print(res)