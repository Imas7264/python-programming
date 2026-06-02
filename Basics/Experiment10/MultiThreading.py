import threading

class MyThread(threading.Thread):
 def run(self):
  for i in range(5):
   print(f"Hello from {self.name} - {i}")

thread1 = MyThread(name='Thread-1')
thread2 = MyThread(name='Thread-2')

thread1.start()
thread2.start()

thread1.join()
thread2.join()

print("Main thread finished.")
