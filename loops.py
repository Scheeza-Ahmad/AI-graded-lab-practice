# for i in range(10):
#     print('The number is : ', i)

# # print all even numbers between 1 and 50
# for i in range (0,50):
#     if(i%2==0):
#         print(i," ")
# # print multiplication table 
# num=int(input('Enter the number: '))
# for i in range(0,13):
#     print(num,'x',i,'=',num*i)

# # sum of numbers from 1 to n 
# n=int(input('The number n is : '))
# s=0
# for i in range(1,n+1):
#     s+=i
# print('The sum of numbers from 1 to n is : ',s)

# # Factorial of a number
# f = int(input('Enter the number: '))
# fact = 1

# if f < 0:
#     print('Factorial of a negative number does not exist')
# else:
#     for i in range(1, f + 1):
#         fact *= i
#     print('The factorial of', f, 'is:', fact)

# # square f number from 1-10
# for i in range(1,11):
#     print('The square of ',i,' is : ',i*i)
# # take 10 numbers from user and print whether it is positive negative or zero 
# for i in range(0,11):
#     n=int(input('Enter the number :'))
#     if(n==0):
#         print('The number is zero')
#     elif(n<0):
#         print('The number is negative')
#     else:
#         print('The number is positive')

# # Print all numbers between 1 and 100 that are divisible by both 3 and 5.
# for i in range(1,100):
#     if(i%3==0 and i%5==0):
#         print(i," ")

# # print pyramid 
# rows=int(input('Enter the number of rows : '))
# for i in range(1,rows):
#     print('*'*i)

# for i in range(rows,0,-1):
#     print('*'*i)
    
# # print the numbers between 1-10 with the interval of 2 numbers 
# for i in range(0,10,2):
#     print(i,' ')

# #print the numbers from 10-1 with the interval of -2
# for i in range(10,0,-2):
#     print(i,' ')

# # print a triangle 
# r=int(input('Enter the rows : '))
# star=1
# for i in range(r,0,-1):
#     print(' '*(i-1),'*'*star)
#     star+=1

# # Perfect triangle in center 
# p=int(input('Enter the rows : '))
# for i in range(1,p+1):
#     print(' '*(p-i),'*'*(2*i-1))

# # number pyramid 
# for i in range(1,6):
#     print(' '*(6-i),str(i)*(2*i-1))

# count the number of digits a number has 
numbersss=int(input('Enter a number : '))
# abs ka kaam hai ka agar number negative bhi ho to usa positive kr daiga 
print(len(str(abs(numbersss)))) 
print(''.join(reversed(str(numbersss))))