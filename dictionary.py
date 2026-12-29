import json
from difflib import get_close_matches
from pathlib import Path

with open(Path(__file__).resolve().parent / "data.json", encoding="utf-8") as f:
    data = json.load(f)

# Maps lowercase spellings to the real keys, for terms like "EU Council"
keys_by_lowercase = {key.lower(): key for key in data}

def translate(word):
    word = word.lower()
    if word in data:
        return data[word]
    elif word.title() in data:
        return data[word.title()]
    elif word.upper() in data:
        return data[word.upper()]
    elif word in keys_by_lowercase:
        return data[keys_by_lowercase[word]]
    elif len(get_close_matches(word , data.keys())) > 0 :
        print("did you mean %s instead" %get_close_matches(word, data.keys())[0])
        decide = input("press y for yes or n for no")
        if decide == "y":
            return data[get_close_matches(word , data.keys())[0]]
        elif decide == "n":
            return("pugger your paw steps on wrong keys ")
        else:
            return("You have entered wrong input please enter just y or n")
    else:
        return("pugger your paw steps on wrong keys")



word = input("Enter the word you want to search")
output = translate(word)
if type(output) == list:
    for item in output:
        print(item)
else:
    print(output)
