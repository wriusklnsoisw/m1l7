math = int(input('enter your math marks')) 
english = int(input('enter your english marks'))
science = int(input('enter your science marks'))
technology = int(input('enter your tech marks'))
coding = int(input('enter your coding marks'))

average = (math + english + science + technology + coding) / 5

validRange = range(0,101)

if average in range(91,100):
    print('your grade is a1')
elif average in range(81,90):
    print('your grade is a2')
elif average in range(71,80):
    print('your grade is a3')
elif average in range(61,70):
    print('your grade is a4')
else:
    print('your grade is a5') 
