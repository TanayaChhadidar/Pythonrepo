import threading

def table():
    for i in range(1, 11):
        print(5, "x", i, "=", 5*i)

t1 = threading.Thread(target=table)
t1.start()
t1.join()