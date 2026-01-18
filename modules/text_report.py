"""
TEXT - REPORT : 
This is the storage engine.
- Takes information from the analyzer and saves it in either a json format or a txt format.
"""
# from .text_statistics import  return_stat_value


def dict_to_text (stats : dict) : # Turns dictionary into texts for easy report storage.

    lines = []
    for key , value in stats.items() : 
        lines.append(f"{key} : {value}")    
    return "\n".join(lines)            



def save_analysis (stats) : 

    file_name = input("Enter file name : ")

    with open (file_name ,  "w" , encoding= "utf-8") as file :
        file.write (" ===== TEXT-ANALYZER-REPORT ===== \n\n")
        file.write(stats)
        print("File saved successfully.")


# save_analysis()
