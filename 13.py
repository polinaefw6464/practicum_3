n,c,k=map(int,input().split())
chtuk=n*c
stranica=((k-1)//chtuk)+1
gdemi=(k-1)%chtuk
stolb=(gdemi//n)+1
stroka=gdemi%n+1
print(stranica,stolb,stroka)