def num():
    for i in range(1,31):
       if i%2 == 0:
           yield i
g = num()
for i in g:
    print(i,end=" ")

        