import json
from difflib import get_close_matches
from pathlib import Path

with open(Path(__file__).resolve().parent / "data.json", encoding="utf-8") as f:
    data = json.load(f)

# Maps each lowercase spelling to every key that shares it, e.g. "march" and "March"
keys_by_lowercase = {}
for key in data:
    keys_by_lowercase.setdefault(key.lower(), []).append(key)

def definitions(word):
    keys = keys_by_lowercase[word.lower()]
    if len(keys) == 1:
        return data[keys[0]]
    # Label each definition so it is clear which entry it belongs to
    return ["%s: %s" % (key, item) for key in keys for item in data[key]]

def translate(word):
    word = word.lower()
    if word in keys_by_lowercase:
        return definitions(word)
    elif len(get_close_matches(word , data.keys())) > 0 :
        print("did you mean %s instead" %get_close_matches(word, data.keys())[0])
        decide = input("press y for yes or n for no")
        if decide == "y":
            return definitions(get_close_matches(word , data.keys())[0])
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
