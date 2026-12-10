import threading

a = [1, 2, 3, 4, 5]

def total():
    print("Sum:", sum(a))

def product():
    p = 1
    for i in a:
        p *= i
    print("Product:", p)

t1 = threading.Thread(target=total)
t2 = threading.Thread(target=product)

t1.start()
t2.start()

t1.join()
t2.join()