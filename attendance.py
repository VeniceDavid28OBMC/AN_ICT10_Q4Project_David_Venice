import numpy as np
import matplotlib.pyplot as plt
from pyscript import display, document

days = np.array(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
absences = np.array([0, 0, 0, 0, 0])

def show_graph():
    plt.close()

    fig, ax = plt.subplots()
    ax.plot(days, absences, marker="o")

    ax.set_title("Attendance Tracker")
    ax.set_xlabel("Days")
    ax.set_ylabel("Absences")
    ax.grid(True)

    document.getElementById("output").innerHTML = ""
    display(fig, target="output")


def add_data(event):
    day = document.getElementById("day").value
    value = document.getElementById("absences").value

    if value == "":
        value = 0
    else:
        value = int(value)

    index = list(days).index(day)
    absences[index] = value

    show_graph()


show_graph()