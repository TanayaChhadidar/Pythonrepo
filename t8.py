import threading

def student():
    print("Tanaya")

def teacher():
    print("Teacher")

t1 = threading.Thread(target=student)
t2 = threading.Thread(target=teacher)

t1.start()
t2.start()

t1.join()
t2.join()