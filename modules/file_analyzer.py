"""
FILE ANALYZER : 
Opens a .txt file , read from it and validates : 
file existence , file is readable and file is not empty.
"""


# file_name = "/home/zynx/Documents/text-analyzer/data/practice_text_analyzer.txt"

def read_file(file_name) :
    try : 
        with open ( file_name , "r") as file : 
            content = file.read()
            if not content.strip() : 
                print ("Value Error : File is empty.")
            return content 
    except FileNotFoundError : 
        print(f"No file with found in path : {file_name}")        
    except FileExistsError: 
        print("File name already exist.")





