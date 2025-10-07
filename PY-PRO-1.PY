print('Welcome To Interactive Personal Data Collector !!')


name = input('Enter Your Name :-')
age = int(input('Enter Your Age :-'))
height = float(input('Enter Your Height in meters :-'))
num = int(input('Enter Your Favourite Number :-'))

print('Thank You ! Here Is The Information We Collected :')

print('Name : ',name ,end=" ")
print(',(Type :',type(name) ,end=" ")
print(',Memory Address :',id(name),end=' ')
print(')')

print('Age : ',age ,end=" ")
print(',(Type :',type(age) ,end=" ")
print(',Memory Address :',id(age),end=' ')
print(')')

print('Height : ',height ,end=" ")
print(',(Type :',type(height) ,end=" ")
print(',Memory Address :',id(height),end=' ')
print(')')

print('Name : ',num ,end=" ")
print(',(Type :',type(num) ,end=" ")
print(',Memory Address :',id(num),end=" ")
print(')')

byear = 2025 - age

print('Your Birth Year Is Approximately :',byear, end=" ")
print('According to your age of',age)

print('Thank You For Using Personal Data Collector !!')
