import os
import time
import multiprocessing

def cpu_bound_task(n):
    total = 0
    for i in range(n):
        total += i * i
    return total

def io_bound_task(n):
    for i in range(n):
        with open("log.txt", "a") as f:
            f.write(f"Iteration {i}\n")
        time.sleep(0.01)

def run_process(target, args, nice_value=0, cpu_core=None):
    p = multiprocessing.Process(target=target, args=args)
    p.start()

    time.sleep(0.1)  # ensure process starts

    os.system(f"renice {nice_value} -p {p.pid} >/dev/null 2>&1")

    if cpu_core is not None:
        os.system(f"taskset -cp {cpu_core} {p.pid} >/dev/null 2>&1")

    return p