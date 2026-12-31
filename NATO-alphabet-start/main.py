import pandas
file = pandas.read_csv("nato_phonetic_alphabet.csv")

dict = {row.letter :row.code for(index,row) in file.iterrows() }

user = input("enter your name ").upper()

list = [dict[letter] for letter in user]

print(list)