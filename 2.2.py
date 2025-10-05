x=int(input('введите число '))
chas=x//(60*60)
minuta=x//60-chas*60
sek=x-chas*60*60-minuta*60
print(chas, 'часов',minuta, 'минутя',sek, 'секунд')