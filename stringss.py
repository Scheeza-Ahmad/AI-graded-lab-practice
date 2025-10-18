# # find index batata hai 
# print('My name is scheeza'.find('s'))
# h='hello world'
# print(h.replace('world','python'))
# # print(dir(str))
# # print(help(str.partition))


# # number ko reverse karo 
# number=int(input('Enter the number : '))
# n=list(str(abs(number)))
# n.reverse()
# print(''.join(n))#yeh aik list ko string main convert karta hai 

# slicing 
label='My name is Scheeza'
print(label[1:len(label):2])

array=[1,2,3,4,5]
print(array[:len(array):2])

# check if the two strings are palindrome or not 
str1='mal'
str2=''
for i in range(len(str1)):
    str2=str1[::-1]

print(str2)
if(str1==str2):
    print('The string is a palindrome')
else:
    print('It is not a palindrome')


#check if the number is a palindrome or not 
m=int(input('Enter a number : '))
str4=str(m)
str5=''
for i in range(len(str4)):
    str5=str4[::-1]
print(str5)
if(str4==str5):
    print('The string is a palindrome')
else:
    print('It is not a palindrome')
