# from multiprocessing import Process

# class Animal(Process):
#     def run(self):
#         for i in range(5):
#             print("Animal makes a sound")

# class Human(Process):
#     def run(self):
#         for i in range(5):
#             print("Human speaks")

# if __name__ == "__main__":
#     a = Animal()
#     h = Human()

#     a.start()
#     h.start()

#     a.join()
#     h.join()

#     print("Main process finished")


from multiprocessing import Process
import csv

class ReadFile1(Process):
    def run(self):
        with open(r"C:\Users\Hp\Desktop\csv_file\New Sample data.csv", "r") as file:
            reader = csv.reader(file)

            for i in reader:
                print("Process 1:", i)


class ReadFile2(Process):
    def run(self):
        with open(r"C:\Users\Hp\Desktop\csv_file\east.csv", "r") as file:
            reader = csv.reader(file)

            for row in reader:
                print("Process 2:", row)

if __name__ == "__main__":
    p1 = ReadFile1()
    p2 = ReadFile2()

    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("Processes have finished execution")