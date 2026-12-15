import threading

def prime():
    n = 7
    if n > 1:
        for i in range(2, n):
            if n % i == 0:
                print("Not Prime")
                return
        print("Prime")

t1 = threading.Thread(target=prime)
t1.start()
t1.join()