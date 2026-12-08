import spacy

nlp = spacy.load('en_core_web_lg')

def clean_function (text):
    text = text.lower()
    text = nlp(text)
    text = [t for t in text]
    text = [t for t in text if not t.is_punct]
    text = [t for t in text if not t.is_stop]
    text = [t.lemma_ for t in text]
    text = [str(t) for t in text]
    text = " ".join(text)
    return text

data = input("Enter sentence: ")

clean_data = clean_function(data)
print(clean_data)
