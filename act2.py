s1={8,6,7}
s2={'b','e','o'}
s3=list(zip(s1,s2))
print(s3)
list1=[30,60,70,80]
list2=[300,600,700,800]
for x,y in zip(list1,list2[::-1]):
    print(x,y)

word = ['Hello','Byee','School']
number =[2014,1978,3025]

ndick={word:number for word,number in zip(word,number)}
print('{}'.format(ndick))