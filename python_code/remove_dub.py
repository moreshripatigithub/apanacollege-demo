a = [1,2,3,2,1,2,34,]
remove_dub = set()
store_dub = set()
for i in a:
    if i in remove_dub:
        store_dub.add(i)
    else:
        remove_dub.add(i)
print(store_dub)
print(remove_dub)