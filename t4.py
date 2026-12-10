import threading

def odd():
    for i in range(1, 10, 2):
        print(i)

t1 = threading.Thread(target=odd)
t1.start()
t1.join()