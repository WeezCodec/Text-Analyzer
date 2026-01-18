"""
TEXT_STATISTICS : 
This is  the analysis engine : 
calculates word count , character count , sentence count and ,most common words
Accepts text only , not file paths
Returns data ( dictionary , numbers)

"""
# from file_analyzer import read_file, file_name

from .utils import sentence_splitting , word_split
from collections import Counter


def char_count(text) :  # Counts characters and returns a value.
    count_chars = len(text)
    return count_chars


def sentence_count(text) : # Counts sentence and returns a value.
    count_sentences = len(sentence_splitting(text)) # this is coming from utils.py module
    return count_sentences

# print(sentence_count(read_file(file_name)))


def word_count(text) : #Counts words and returns a value.
    count_words =  len(word_split(text)) # This is coming from the utils.py module
    return count_words



def freq_word (text) : # Analyze most frequent word and number of times it appeared.
    generated_words = word_split(text) # This is coming from utils.py modules

    STOP_WORDS = {
        "the" , "and" , "is" , "to" , "of" , "in" , "on" , "a" , "an" , 
        "for" , "with" , "as" , "by" , "at" , "from" , "it" , "this"
    }
    filtered_words = [ w for w in generated_words if w not in STOP_WORDS]
    frequency = Counter(filtered_words)
    most_common , freq = frequency.most_common(1)[0]
    return most_common , freq


def return_stat_value (text) : 

    count_chars = char_count(text)
    count_words = word_count(text)
    count_sentences = sentence_count(text)
    most_common , freq = freq_word(text)

    return { 
        "Charcter-Count" : count_chars , 
        "Word-Count" : count_words , 
        "Sentence-Count" : count_sentences ,
        "Most-Common_word" : most_common , 
        "Most-Frequent_word" : freq
    }

# most_common , freq = freq_word(read_file(file_name))     # Assigns the return value from freq_word() so thatthey can be unpacked from the tuple.

# # statistics =  {        # Takes in all returned values of the functions and assign them to their respective keys.
# #     "Character-Count" : char_count(read_file(file_name)) ,
# #     "Word-Count" : word_count(read_file(file_name)) ,
# #     "Sentence-Count" : sentence_count(read_file(file_name)) , 
# #     "Most-Common-Word" : most_common ,
# #     "Most-Frequent-Word" : freq
# # }


