amt=int(input())
q=int(input())
a=amt*q
d=a*0.10
if(a>=1000):
    print("10% discount applicable")
    print("amount payable:",a-d)
else:
    print("amount payable:",a)
