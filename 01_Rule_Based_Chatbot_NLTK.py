from nltk.chat import Chat

conv = [
    ["hi|hello|hey|namaste",["Welcome to the club","Apka swagat hai","Hi there!"]],
    ["admissions|admission|join|apply",["Starting from June","June se chalu hoga","May ke baad se"]],
    ["fees|fee|price|money|paisa|amount",["Contact Office","Affordable","Scholarship await"]],
]

chat = Chat(conv)
print("Welcome to our college")

while True:
    ques = input("Enter your question: ")
    if ques == "quit":
        print("Goodbye")
        break
    elif chat.respond(ques) is not None:
        ans = chat.respond(ques)
        print(ans)
    else:
        print("Sorry, no response")
