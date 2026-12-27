def frequency(*args):
    freq ={}
    for i in args:
        if i in freq:
            freq[i]+=1
        else:
            freq[i]= 1
    return freq
result = frequency(1,1,2,3,4,2,1,5)
prin