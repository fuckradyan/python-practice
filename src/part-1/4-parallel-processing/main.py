import random
import math
import time
import json
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from multiprocessing import Pool, Process, Queue, cpu_count


def generate_data(n):
    return [random.randint(1, 1000) for _ in range(n)]


def process_number(number):
    if number < 2:
        return False
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:
            return False
    return True


def thread_pool_processing(data):
    with ThreadPoolExecutor() as executor:
        results = list(executor.map(process_number, data))
    return results


def process_pool_processing(data):
    with Pool(processes=cpu_count()) as pool:
        results = pool.map(process_number, data)
    return results


def worker(input_chunk, output_queue):
    res = [process_number(x) for x in input_chunk]
    output_queue.put(res)


def process_queue_processing(data, chunks=cpu_count()):
    q = Queue()
    size = len(data) // chunks
    processes = []
    results = []

    for i in range(chunks):
        chunk = data[i * size : (i + 1) * size] if i < chunks - 1 else data[i * size :]
        p = Process(target=worker, args=(chunk, q))
        processes.append(p)
        p.start()

    for _ in processes:
        results.extend(q.get())

    for p in processes:
        p.join()

    return results


def single_process_processing(data):
    return [process_number(x) for x in data]


def benchmark():
    n = 100000
    data = generate_data(n)

    timings = {}

    start = time.time()
    single_results = single_process_processing(data)
    timings["single"] = time.time() - start

    start = time.time()
    thread_results = thread_pool_processing(data)
    timings["thread_pool"] = time.time() - start

    start = time.time()
    pool_results = process_pool_processing(data)
    timings["process_pool"] = time.time() - start

    start = time.time()
    queue_results = process_queue_processing(data)
    timings["process_queue"] = time.time() - start

    print("Время выполнения (сек):")
    for k, v in timings.items():
        print(f"{k}: {v:.2f}")

    with open("results.json", "w", encoding="utf-8") as f:
        json.dump(
            {
                "single": single_results,
                "thread_pool": thread_results,
                "process_pool": pool_results,
                "process_queue": queue_results,
            },
            f,
            ensure_ascii=False,
        )


if __name__ == "__main__":
    benchmark()
