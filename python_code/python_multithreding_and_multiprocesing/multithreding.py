import csv
from threading import Thread

class animal(Thread):
    def run(self):
        for i in range(5):
            print("Animal makes a sound")

class human(Thread):
    def run(self):
        for i in range(5):
            print("Human speaks")

if __name__ == "__main__":
    a = animal()
    h = human()
    a.start()
    h.start()

    a.join()
    h.join()

print("Threads have finished execution")
