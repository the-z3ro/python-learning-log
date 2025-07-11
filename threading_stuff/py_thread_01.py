import threading
import time

start = time.perf_counter()

def do_something(sec):
    print(f'Sleeping for {sec} second...')
    time.sleep(sec)
    print('Done Sleeping!\n')

# do_something()
# do_something()
# t1 = threading.Thread(target=do_something)
# t2 = threading.Thread(target=do_something)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# threads = []

for _ in range(10):
    t = threading.Thread(target=do_something, args=[1.5])
    t.start()
    # threads.append(t)

# for thread in threads:
#     thread.join()


finish = time.perf_counter()

print(f"Finished in {round(finish - start, 2)} seconds" )