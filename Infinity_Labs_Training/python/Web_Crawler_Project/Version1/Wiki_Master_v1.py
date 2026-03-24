"""
Wikipedia Crawler Master
Author: Afik Yarimi
Description: Runs multiprocessing and starts multiple workers (consumers).
Infinity Labs R&D
"""

import multiprocessing
from Wiki_Crawler_Consumer import wiki_consumer
import os

def start_workers(page_title_to_start, n):
    processes = []
    p = multiprocessing.Process(target=wiki_consumer, args=(page_title_to_start, ))
    p.start()
    processes.append(p)
    for _ in range(n-1):
        p = multiprocessing.Process(target=wiki_consumer)
        p.start()
        processes.append(p)

    for p in processes:
        p.join()

def main():
    num_workers = int(os.getenv("WORKERS", "6"))
    page_to_start = os.getenv("SEED_TITLE")
    start_workers(page_to_start, num_workers)

if __name__ == "__main__":
    main()