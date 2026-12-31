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

# import pandas 

# data1 = pandas.read_csv("file1.txt", header=None)
# list1 = data1[0].to_list()



# data2 = pandas.read_csv("file2.txt" , header=None) 
# list2 = data2[0].to_list()

# common_list = [n for n in list1 if n in list2 ]
# print(common_list)


# dictionary comprehension 
# import random

# names = ["ram", "shyam" , "bolgad" , "safalta"     ]

# new_dict = {  students:random.randint(1,100)   for students in names}

# passed_students = {students :score for (students,score) in new_dict.items() if score > 50 }
# print(passed_students)


# sentence = "What is the Airspeed Velocity of an Unladen Swallow?"
# result = {word :len(word) for word in sentence.split()}
# print(result)
import pandas
weather_c = {"Monday": 12, "Tuesday": 14, "Wednesday": 15, "Thursday": 14, "Friday": 21, "Saturday": 22, "Sunday": 24}

weather_f = {day : (temp_c * 9/5) + 32 for(day,temp_c) in weather_c.items() }

df = pandas.DataFrame(list(weather_f.items() ), columns=["day" , "temp"])

for (index, row) in df.iterrows():
    print(row)