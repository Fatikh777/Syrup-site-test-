a=[[4,5,6],[3,1,2],[7,5,9]]
s=0
for i in range(len(a)):
    for j in range(len(a[i])):
        s+=a[i][j]
print(s)
