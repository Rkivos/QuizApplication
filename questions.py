from data import QUESTION_FILE
import os

# Create questions.txt only if it doesn't exist
def create_default_questions():

    if not os.path.exists(QUESTION_FILE):
        open(QUESTION_FILE, "w").close()


# Load questions by category
def load_questions(category):

    questions = []

    try:
        file = open(QUESTION_FILE, "r")

        for line in file:

            data = line.strip().split("|")

            if len(data) == 7 and data[0] == category:

                questions.append({
                    "question": data[1],
                    "A": data[2],
                    "B": data[3],
                    "C": data[4],
                    "D": data[5],
                    "answer": data[6]
                })

        file.close()

    except:
        pass

    return questions