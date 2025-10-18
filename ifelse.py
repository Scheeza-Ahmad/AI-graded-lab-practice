
# Logical operations and if else 
# and or not use karta hai python main 
num=int(input('Enter the number : '))
if num<0:
    print('The number is negative')
elif num>0 and num<100:
    print('Number is between 1 and 100')
elif num==50 or num==80:
    print('Number is 50 or 80')
else:
    print('Number is greater then 100')