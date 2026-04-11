a = [1,2,3,2,1]
res=[]
for i in a:
    if i not in res:
        res.append(i)
print(res)



st = 'shrrrh'
nb=''
for i in st:
    if i not in nb:
        nb=nb+i
print(nb)