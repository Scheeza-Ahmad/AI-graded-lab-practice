# numbers=[1,2,32,4]
# print(numbers)
# print(numbers.index(32))#index of a specific element
# print(dir(numbers))
# print(f'The last element is : {numbers.pop()}')
# print(f'The first element is : {numbers[0]}')
# mid=int(len(numbers)/2)
# print(numbers[mid])
# take 5 numbers from list and store in list 
# li=[]
# for i in range(5):
#     num=int(input('Enter a number'))
#     li.append(num)
# print(li)

# # Find the sum and average of all elements in a list.
# s=0
# avg=0
# for i in range(5):
#     s+=li[i]
# print(s)
# print(f'The average of the list is : {s/int(len(li))}')
# # min and max 
# li.sort()
# print(li[0])
# print(li.pop())

# # reverse the list without reverse function
# for i in range(len(li)-1,-1,-1):
#     print(li[i],' ')

# # seperate positive and negative elements in two different lists
# positive=[]
# negative=[]
# num=[1,2,-1,-2,90,78,-56]
# for i in range(len(num)):
#     if(num[i]<0):
#         negative.append(num[i])
#     else:
#         positive.append(num[i])

# print(positive)
# print(negative)

# # remove all duplicates from list
# org=[11,2,3,4,4,1,5,6,3,9]
# print(set(org))
# list1=[1,2,3,4]
# list2=[5,6,7,8]
# # Merge two lists into a single list.
# list1.extend(list2)#yeh none return karta hai isi liya list ko extend kar ka 
# print(list1)
# Take 10 integers from the user and print only unique numbers.
# list3=[]
# for i in range(10):
#     n=int(input('Enter the number'))
#     list3.append(n)

# print(set(list3))

# # Create a list of squares of all numbers from 1 to 10.
# list4=[1,2,3,4,4,9]
# sqlist=[]
# for i in range(len(list4)):
#     sqlist.append(list4[i]*list4[i])
# print(sqlist)
# # Count how many times a number appears in the list.
# print(list4.count(4))

# # Replace all negative numbers in a list with 0.
# list5=[-1,-2,78,89,-8]
# for i in range(len(list5)):
#     if(list5[i]<0):
#         list5[i]=0
# print(list5)
# print(''.join(str(list5)))#yeh aik continous string bana gi 
# print(''.join(map(str,list5)))

# # Find the sum of elements at even indexes.
# list6=[1,2,3,4,4,9]
# su=0
# for i in range(len(list6)):
#     if i%2==0:
#         su+=list6[i]
# print(su)

# # check if two lists are equal 
# li1 = [1,2,3,4,5]
# li2 = [1,2,3,4,9]

# if len(li1) != len(li2):
#     print("They are not equal")
# else:
#     equal = True
#     for i in range(len(li1)):
#         if li1[i] != li2[i]:
#             equal = False
#             break
#     if equal:
#         print("They are equal")
#     else:
#         print("They are not equal")

# check palindrome 
