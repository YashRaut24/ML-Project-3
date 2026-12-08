import pandas as pd
import spacy

nlp = spacy.load('en_core_web_lg')

def clean_function(text):
    text = text.lower()
    text = text.strip()
    return text

data = pd.read_csv("food.csv")
data["clean_food_name"]= data["food_name"].apply(clean_function)
data["vector_food_name"] = data["clean_food_name"].apply(nlp)

user_food = input("Enter food you like: ")
clean_user_food = clean_function(user_food)
vector_user_food = nlp(clean_user_food)

score1 = []
for row in data["vector_food_name"]:
    s_score = row.similarity(vector_user_food)
    score1.append(s_score)

data["s1_score"] = score1
max_index = data["s1_score"].argmax()
print(max_index)

row = data.iloc[max_index]
print(row)

data["clean_matchers"] = data["matchers"].str.replace("|"," ").str.lower()
data["vector_matchers"] = data["clean_matchers"].apply(data)

user_matchers = row["matchers"]
clean_user_matchers = user_matchers.replace("|"," ").lower()
vector_user_matchers = nlp(clean_user_matchers)

score2 = []
for row in data["vector_matchers"]:
    s_score2 = row.similarity(vector_user_matchers)
    score2.append(s_score2)

data["s2_score"] = score2
sorted_score = data["score2"].argsort()[::-1]

recommended_index = sorted_score[1:11]
recommended_food = data.iloc[recommended_index]
print(recommended_food["food_name"])
