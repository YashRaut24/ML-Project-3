import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

data = pd.read_csv("faq.csv")
cv = CountVectorizer()
vectors_quus = cv.fit_transform(data["qts"])

while True:
    ques = input("What are you looking for?")

    if ques == "quit":
        exit()
    user_vector = cv.transform([ques])
    cs = cosine_similarity(vectors_quus, user_vector)
    cs = cs.flatten()

    index = cs.argmax()
    row = data.iloc[index]
    print(row["ans"])