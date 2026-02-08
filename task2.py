def calc(a,b,o):
      a=int(input('Enter first number:'))
      b=int(input('Enter second number:'))
      o=(input('Enter opperation(+,-,*,/):'))
      if o=='+':
            print(a+b)
      elif o=='-':
            print(a-b)
      elif o=='*':
            print(a*b)
      elif o=='/':
            print(a/b)
      else:
            print('Please enter valid opperation')

calc(0,0,0)
            