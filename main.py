import data
# This file should be soley for calling, no logic

def main():
    stopPhrases = ["end","stop","quit","exit","close"]
    command_input = ""
    while command_input not in stopPhrases:
        command_input = input("Immersion Tracker $ ").lower()

        if command_input == "new":
            data_input = input("Input:Title Media_Type ").split()
            
            while len(data_input) < 2:
                data_input = input("Input:Title Media_Type ").split()
                
            data.new_entry(Title=data_input[0],Media_Type=data_input[1])

        elif command_input == "get-key":
                data_input = input("Input: Title/letters included in title ")
                data.get_key(Text=data_input)

        elif command_input == "log":
                data_input = input("Input: mediaID time_spent date time_start time_end characters ").split()
                data.log(data_input)
              



main()
