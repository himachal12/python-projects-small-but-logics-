# import csv
# temparture = []
# with open("weather_data.csv") as data_file :
#     data = csv.reader(data_file)
#     for row in data :
#         if row[1] != "temp" :
#             temparture.append(int(row[1]))

# print(temparture)


# import pandas 

# data = pandas.read_csv("weather_data.csv")
# day_row = data[data["day"] == "Monday"]
# cel =((day_row["temp"]) *1.8 + 32).item()
# print(cel)




# squirall dataset 
import pandas 
squirrel_data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
gray_count = len(squirrel_data[squirrel_data["Primary Fur Color"] == "Gray"])
red_count = len(squirrel_data[squirrel_data["Primary Fur Color"] == "Cinnamon"])
black_count = len(squirrel_data[squirrel_data["Primary Fur Color"] == "Black"])

dict = {
    "fur color" : ["red","black","gray"],
    "count" : [red_count,black_count,gray_count]

}

dataframe =pandas.DataFrame(dict)
dataframe.to_csv("squirallel csv")

