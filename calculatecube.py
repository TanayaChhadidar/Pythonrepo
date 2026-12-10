import threading

def cube():
    for i in range(1, 6):
        print(i*i*i)

t1 = threading.Thread(target=cube)
t1.start()
t1.join()