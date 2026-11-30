'''
Find the frequecy of the character for the given name
'kirankumar'
k - 2
i - 1
r - 2
a - 2
n - 1
u - 1
m - 1
'''
def getfrequency(name:str): #aab
    dict ={}
    for i in name:
        if dict.__contains__(i):
            val = dict[i]
            dict[i]=val+1
        else:
            dict[i]=1
    return dict
print(getfrequency("kirankumar"))
'''
encrypt the given string 
input : abc 
res : zyx
'''
def encrypt(name:str): #abc
    name = name.lower()
    res = ''
    alpha ='abcdefghijklmnopqrstuvwxyz'
    for ch in name:
      res = res + alpha[25-alpha.index(ch)]
    return res
