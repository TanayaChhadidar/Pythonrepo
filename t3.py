import threading

def even():
    for i in range(2, 11, 2):
        print(i)

t1 = threading.Thread(target=even)
t1.start()
t1.join()