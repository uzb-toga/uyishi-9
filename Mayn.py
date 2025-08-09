#birinchi
for i in range(1, 22,2):
    if i % 2 != 0:
        print(i)
        
        
#ikkinchi
yigindi = 0
for i in range(5):
    son = int(input(f"{i+1}-sonni kiriting: "))
    yigindi += son
print("Yig'indisi:", yigindi)


#uchinchi
matn = input("Matn kiriting: ")
unlilar = "aeiouAEIOU"
for harf in matn:
    if harf in unlilar:
        print(harf, end="")


#tortinchi
n = int(input("Son kiriting: "))
faktorial = 1
for i in range(1, n+1):
    faktorial *= i
print("Faktorial:", faktorial)


#beshinchi
sonlar = [-5, 3, -2, 7, 0, 4, -1]
for son in sonlar:
    if son > 0:
        print(son)



