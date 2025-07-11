import concurrent.futures
import time

start = time.perf_counter()

def do_something(sec):
    print(f'Sleeping for {sec} second...')
    time.sleep(sec)
    return f'Done Sleeping! for {sec} second(s)'

# with concurrent.futures.ThreadPoolExecutor() as executer:
#     f1 = executer.submit(do_something, 1)
#     f2 = executer.submit(do_something, 1) 

#     print(f1.result())
#     print(f2.result())

# with concurrent.futures.ThreadPoolExecutor() as executer:
#     secs = [1, 2, 3, 4, 5]
#     results = [executer.submit(do_something, sec) for sec in secs] # Using List Comprehension

#     for f in concurrent.futures.as_completed(results):
#         print(f.result())

with concurrent.futures.ThreadPoolExecutor() as executer:
    secs = [6,3,4,5,2,1]
    results = executer.map(do_something, secs)

    for result in results:
        print(result)

finish = time.perf_counter()

print(f"Finished in {round(finish - start, 2)} seconds" )