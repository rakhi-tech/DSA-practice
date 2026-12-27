def square():
    for i in range (1,11):
        yield i*i

g = square()
for i in g:
    print(i)