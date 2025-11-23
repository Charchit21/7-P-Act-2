my_dict = {}
my_dict = {1 : 'first', 2 : 'second'}
my_dict = {'name' : 'Jone', 1 : [2, 3, 4, 5]}
my_dict = {'name' : 'Jake', 'age' : 25 }
print(my_dict['name'])
print(my_dict.get('age'))
my_dict['age'] = 27
print(my_dict)
my_dict['Address'] = 'Downtown'
print(my_dict)
my_dict.pop('age')
print(my_dict)
print("Address: ", my_dict.get('Address'))
my_dict.clear()
print(my_dict)      