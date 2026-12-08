import spacy

nlp = spacy.load("en_core_web_lg")

doc = nlp("Hi hello how are you")
vdoc = nlp(doc)

print(vdoc.vector)
print(vdoc.vector.shape)
