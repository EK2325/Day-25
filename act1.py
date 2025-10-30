num1=[1,2,3]
num2=[5,6,7]
r=map(lambda x,y: x+y,num1,num2)
print("Addition of two lists ")
print(list(r))

num = [1,2,3,4,5,6,7]

def sq(n):
    return n*n

square=list(map(sq,num))
print("Square of numbers in list are:")
print(square)