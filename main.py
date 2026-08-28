string = input('please enter your string:')

string2 = ('')

for i in string:

    string2 = i + string2

    print(string2)

print('you have entered', string)
print('the reverse of the string is', string2)