
from pyscript import document

class Classmate:
    def __init__(self, name, section, subject):
        self.name = name
        self.section = section
        self.subject = subject

    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.subject}."

classmates = []

def add_classmate(event):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    if name and section and subject:
        classmates.append(Classmate(name, section, subject))

    document.getElementById("name").value = ""
    document.getElementById("section").value = ""
    document.getElementById("subject").value = ""

def show_list(event):
    display = document.getElementById("display")
    display.innerHTML = ""

    for person in classmates:
        display.innerHTML += person.introduce() + "<br>"