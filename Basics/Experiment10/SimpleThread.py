import threading

def print_hello():
 for i in range(5):
  print(f"Hello from thread! {i}")

t = threading.Thread(target=print_hello)

t.start()

t.join()

print("Main thread finished.")