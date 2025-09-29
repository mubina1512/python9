#3
for i in range(1, 20 , 2):
    print(i)

#2
yigindi=0
for i in range(1,6,1):
    son=int(input(f"{i}-sonni kiriting: "))
    yigindi=yigindi+son
print(yigindi)

#3
matn = "Bizning guruh nomi Lashara"

unlilar = "aeiou"
for harf in matn:
    if harf in unlilar:
        print(harf)

#4
son = int(input("Son kiriting: "))

faktorial = 1
for i in range(1, son+1):
    faktorial = faktorial * i

print( faktorial)

#5
sonlar = [12, -7, 0, 5, -3, 8, -1]

for son in sonlar:
    if son > 0:
        print(son)
