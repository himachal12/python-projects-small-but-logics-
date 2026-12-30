# number = [1,2,3]
# new_list = [n+1 for n in number]
# print(new_list)



# range_list = [n*2 for n in range(1,5)]
# print(range_list)

# name_list = ["angela", "ram", "shyam", "madarchod"]
# list_name_len = [name.upper() for name in name_list if len(name) < 5]
# print(list_name_len)


# list_of_strings = ['9', '0', '32', '8', '2', '8', '64', '29', '42', '99']
# numbers = [int(n) for n in list_of_strings]
# result = [n for n in numbers if n%2 == 0]
# print(result)

import pandas 

data1 = pandas.read_csv("file1.txt", header=None)
list1 = data1[0].to_list()



data2 = pandas.read_csv("file2.txt" , header=None) 
list2 = data2[0].to_list()

common_list = [n for n in list1 if n in list2 ]
print(common_list)
