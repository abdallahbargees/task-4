def issprime(n):
 state=1
 if n==1:
  state=0
 elif n==2:
   state=1

 else:
   for i in range(2,n):
    if n%i==0:
     state=0
     break
    else:
     state=1
 
 if state==0:
  print('not prime')
 else:
  print('prime')
  
issprime(int(input()))
   
 
 