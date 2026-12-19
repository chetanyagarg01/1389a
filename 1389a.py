t=int(input())
for i in range (t): 
    l,r= map(int, input().split())
    x = l 
    y = 2*l 
    if y <=r: 
        print (x, y)
    else:
        print (-1, -1)
        
