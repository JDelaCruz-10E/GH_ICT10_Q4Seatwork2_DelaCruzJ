from pyscript import display, document


class classmate:
    def __init__(self, name, section, fav):
        self.name = name
        self.section = section
        self.fav = fav

    def introduce(self):
        return f"Hello I\'m {self.name} from {self.section}, I like to learn {self.fav}!"


classmates = [
    classmate("Joseph", "Emerald", "TLE"),
    classmate("Erin", "Emerald", "TLE"),
    classmate("Caitlyn", "Emerald", "TLE"),
    classmate("Kyla", "Emerald", "TLE"),
    classmate("Oscar", "Emerald", "TLE")
]

def add(e):
    name = document.getElementById("classmate1").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    new_student = classmate(name, section, subject)
    classmates.append(new_student)

    display(f"{name} added successfully!", append=True, target='output')

def show(e):
    document.getElementById('output').innerHTML = " "

    for student in classmates:
        intro = student.introduce()
        display(intro, target='output')
