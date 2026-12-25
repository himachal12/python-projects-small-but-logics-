with open("./Mail Merge Project Start/Input/Names/invited_names.txt") as names :
    name_list =names.readlines()


with open("./Mail Merge Project Start/Input/Letters/starting_letter.txt") as letters :
    read_letter = letters.read()
    for name in name_list:
       clean_name = name.strip()
       new_letter = read_letter.replace("[name]" , clean_name)
       with open(f"./Mail Merge Project Start/Output/ReadyToSend/letter_for{clean_name}", mode = "w") as completed :
            completed.write(new_letter)           
