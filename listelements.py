import threading

def display():
    a = [10, 20, 30, 40, 50]
    for i in a:
        print(i)

t1 = threading.Thread(target=display)
t1.start()
t1.join()