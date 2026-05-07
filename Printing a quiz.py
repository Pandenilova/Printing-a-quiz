# Step 1: Define the quiz questions
quiz_questions = [
    {
        "question": "How many states in USA?",
        "option1": "51",
        "option2": "50",
        "option3": "52",
        "option4": "53",
        "answer": "50"
    },
    {
        "question": "what killed the dinosaurs?",
        "option1": "meteorite",
        "option2": "volcanic eruption",
        "option3": "climate change",
        "option4": "Tsunami",
        "answer": 'meteorite'
    }
]
score = 0
# - loop through quiz
for q in quiz_questions:
    print("\n"+ q["question"])
    print("1.", q["option1"])
    print("2.", q["option2"])
    print("3.", q["option3"])
    print("4.", q["option4"])
# get the user's answer

#Create a variable to store the score

for q in quiz_questions:
    useranswer = (input(q["question"] + " " + "Your answer (1-4): "))
    if useranswer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Incorrect. The correct answer is:", q["answer"])
    #How can we display the score here?

print("Your final score is:", score)
