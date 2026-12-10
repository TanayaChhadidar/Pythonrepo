import threading

def minimum():
    a = [10, 20, 5, 40, 15]
    print("Minimum:", min(a))

t1 = threading.Thread(target=minimum)
t1.start()
t1.join()