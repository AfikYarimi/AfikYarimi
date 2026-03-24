"""
Download images from DummyJSON, using multiprocessing method.
Author: Afik Yarimi
Reviewer: Bar Leshem Oz
"""

import asyncio
import os.path
import aiohttp
import time

def measure_time(func):
    """
    Decorator to measure the execution time of a function.
    """
    async def wrapper(*args):
        nonlocal func
        start = time.time()
        result = await func(*args)
        end = time.time()
        return result, end - start
    return wrapper

async def fetch_product(session, products_url="https://dummyjson.com/products", product_num=1):
    """
    Gets session (asynchronous), products url, product number.
    Returns the fetched json from DummyJSON.
    """
    prod_url = os.path.join(products_url, str(product_num))
    async with session.get(prod_url) as response:
        return await response.json()

async def producer(queue, products_url="https://dummyjson.com/products", range_id=(1, 101, 1)):
    """
    Gets Asyncio Queue, products url
    Puts the product in the asyncio queue (Consumer gets the items from the queue).
    """
    async with aiohttp.ClientSession() as session:
        for i in range(*range_id):
            product = await fetch_product(session, products_url, product_num=i)
            print("Produced:", product["title"])
            await queue.put(product)

async def download_image(session, url, product_id, dir_save='/home/afik/Exercises/Resource_Management_Ex_1/DummyJSON'):
    """
    Download image saves it on the dir_save folder.
    Returns the image filename.
    """
    image_filename = f"product_{product_id}.jpg"
    async with session.get(url) as response:
        content = await response.read()
    with open(os.path.join(dir_save, image_filename), "wb") as f:
        f.write(content)
    return image_filename

async def consumer(queue, range_id=(1, 101, 1)):
    """
    Gets the responses queue, with the products id range
    Pops asyn
    """
    async with aiohttp.ClientSession() as session:
        for _ in range(*range_id):
            product = await queue.get()
            print("Consumed:", product["title"])
            image_name = await download_image(session, url=product['images'][0], product_id=product['id'])
            product["Image_Name"] = image_name

@measure_time
async def main():
    products_url = "https://dummyjson.com/products"
    total_products = 150
    divisions_num = 15
    queue = asyncio.Queue(maxsize=total_products)
    producers, consumers = set(), set()
    for i in range(divisions_num):
        start = i * total_products // divisions_num + 1
        end = (i + 1) * total_products // divisions_num + 1
        producers.add(producer(queue, products_url, range_id=(start, end, 1)))
        consumers.add(consumer(queue, range_id=(start, end, 1)))
    await asyncio.gather(*producers, *consumers)

if __name__ == '__main__':
    result, time = asyncio.run(main())
    print(f"Async Multi Processing Execution time: {time:.2f} [sec]")