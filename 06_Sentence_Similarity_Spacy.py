import spacy

nlp = spacy.load('en_core_web_lg')

s1 = input("Enter s1: ")
v1 = nlp(s1)

s2 = input("Enter s2: ")
v2 = nlp(s2)

score = v1.similarity(v2)
print(score)
