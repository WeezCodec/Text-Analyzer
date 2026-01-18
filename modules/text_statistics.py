"""
TEXT_STATISTICS : 
This is  the analysis engine : 
calculates word count , character count , sentence count and ,most common words
Accepts text only , not file paths
Returns data ( dictionary , numbers)

"""
from file_analyzer import read_file, file_name
from utils import sentence_splitting , word_split
from collections import Counter



def char_count() :  # Counts characters and returns a value.
    generated_text = read_file(file_name)
    count_chars = len(generated_text)
    return count_chars


def sentence_count() : # Counts sentence and returns a value.
    generated_sentences = sentence_splitting(read_file(file_name)) # this is coming from  utils.py module.
    count_sentences = len(generated_sentences)
    return count_sentences


def word_count() : #Counts words and returns a value.
    generated_words = word_split()  # This is coming from utils.py modules .
    count_words =  len(generated_words)
    return count_words



def freq_word () : # Analyze most frequent word and number of times it appeared.
    generated_words = word_split() # This is coming from utils.py modules

    STOP_WORDS = {
        "the" , "and" , "is" , "to" , "of" , "in" , "on" , "a" , "an" , 
        "for" , "with" , "as" , "by" , "at" , "from" , "it" , "this"
    }
    filtered_words = [ w for w in generated_words if w not in STOP_WORDS]
    frequency = Counter(filtered_words)
    most_common , freq = frequency.most_common(1)[0]
    return most_common , freq

most_common , freq = freq_word()     # Assigns the return value from freq_word() so thatthey can be unpacked from the tuple.

statistics =  {  # Takes in all returned values of the functions and assign them to their respective keys.
    "Character-Count" : char_count() ,
    "Word-Count" : word_count() ,
    "Sentence-Count" : sentence_count() , 
    "Most-Common-Word" : most_common ,
    "Most-Frequent-Word" : freq
}
  

