

from modules.file_analyzer import read_file 
from modules.text_statistics import return_stat_value
from modules.text_report import dict_to_text , save_analysis

def main() : 

    file_name = "/home/zynx/Documents/text-analyzer/data/practice_text_analyzer.txt"

    file = read_file(file_name)

    return_stat= return_stat_value(file)

    save_analysis(dict_to_text(return_stat))

    # char_count(file)
    # sentence_count(file)
    # word_count(file)
     
    # most_common , freq = freq_word(file)     # Assigns the return value from freq_word() so thatthey can be unpacked from the tuple.

#     statistics =  {        # Takes in all returned values of the functions and assign them to their respective keys.
#     "Character-Count" : char_count() ,
#     "Word-Count" : word_count() ,
#     "Sentence-Count" : sentence_count() , 
#     "Most-Common-Word" : most_common ,
#     "Most-Frequent-Word" : freq
#    }
    
    # save_analysis(statistics)





if __name__== "__main__" : 
    main()




