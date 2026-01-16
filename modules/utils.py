"""
These are basic text cleaning tools that other modules can access
It converts all text into small letters  and removes punctuations.
It splits texts into individual sentences.
It converts texts into a list of words
"""
import re # Regular expression module

from file_analyzer import read_file , file_name


def sentence_splitting(text) : 

    abbreviations = ["a.m." , "p.m." , "mr." , "mrs." , "dr."] # collect the abbreviations in a list for protection.

    for abbr in abbreviations : 
        safe = abbr.replace("." , "<DOT>") # This replaces the "." with the <DOT> so it wouldnt be affected while processing.
        text = re.sub(re.escape(abbr) , safe , text , flags= re.IGNORECASE) # changes the abbreviations into a safe version in regex for safe processing.

    sentence = re.split(r"[.!?]+" , text)    # This is splitting the raw texts into sentences on bases of {.!?} and +(if they occur more than once).
    return [s.replace("<DOT>" , ".").strip()  for s in sentence if s.strip()] # replaces back the <DOT> with "."  and clean trailing spaces to avoid messy output.





def clean_text (text) : 

    text_clean = re.sub(r"[^a-zA-Z0-9\s]+" ,"", text)
    return text_clean.lower()



def word_split() : 
    generated_text = clean_text(read_file(file_name))
    split_word = re.findall(r"\b[a-zA-Z]+\b" , generated_text)
    return split_word







