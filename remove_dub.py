a = [1,2,3,2,1]
res=[]
for i in a:
    if i not in res:
        res.append(i)
print(res)