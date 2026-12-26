Document Retrieval system using Python
import re
docs = [
    "Employees get 12 leave days per year.",
    "Office timing are 9AM TO 6PM.",
    "Salary is paid on the last working dayof the month."
    ]
def words(text):
    return set(re.findall(r"\w+", text.lower()))

def retrieve(question):
    question_words = words(question)
    for doc in docs:
        doc_words = words(doc)
        if question_words & doc_words:
            print(doc)

retrieve("How many leave days do employees get?")
#output
Employees get 12 leave days per year.
