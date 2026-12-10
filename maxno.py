import threading

def maximum():
    a = [10, 20, 5, 40, 15]
    print("Maximum:", max(a))

t1 = threading.Thread(target=maximum)
t1.start()
t1.join()