import threading

def count():
    for i in range(10, 0, -1):
        print(i)

t1 = threading.Thread(target=count)
t1.start()
t1.join()