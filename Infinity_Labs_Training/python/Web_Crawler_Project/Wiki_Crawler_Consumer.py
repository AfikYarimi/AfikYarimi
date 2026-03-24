"""
Wikipedia Crawler Consumer
Author: Afik Yarimi
Description: Get Wikipedia link from RabbitMQ Queue, Fetch & Parse.
Stores it in Reddis in the format of {wiki_url: html}
Infinity Labs R&D
"""

import requests
from bs4 import BeautifulSoup
import pika
from urllib.parse import urlparse
import redis
import os
import gzip
import time

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")
RABBITMQ_QUEUE_NAME='Wiki_Links'

DATA_DIR = "/app/data/articles"
os.makedirs(DATA_DIR, exist_ok=True)

redis_db = redis.Redis(host=REDIS_HOST, port=6379, db=0, decode_responses=True)


def save_article_to_disk(title, content):
    """
    Saves article to the Disk.
    """
    safe_title = title.replace("/", "_")
    path = os.path.join(DATA_DIR, f"{safe_title}.txt.gz")
    with gzip.open(path, "wt", encoding="utf-8") as f:
        f.write(content)


def connect_rabbitmq(ip=RABBITMQ_HOST, max_retries=30, delay=1):
    """
    Connect to RabbitMQ Queue - TCP Socket, Default Port: 5672
    """
    for attempt in range(1, max_retries + 1):
        try:
            connection = pika.BlockingConnection(pika.ConnectionParameters(ip))
            print("Connected to RabbitMQ!")
            return connection.channel()
        except:
            print(f"RabbitMQ not ready yet, retrying ({attempt}/{max_retries})...")
            time.sleep(delay)
    raise RuntimeError("Could not connect to RabbitMQ")

def create_rabbitmq_queue(channel, queue_name):
    """
    Create RabbitMQ queue with name queue_name, if queue name exists it does nothing.
    """
    channel.queue_declare(queue=queue_name)
    return channel

def consume_rabbitmq(channel, queue_name, operation_func):
    """
    Consume RabbitMQ queue, if consumer crashes, message is re-queued.
    """
    channel.basic_consume(queue=queue_name, on_message_callback=operation_func, auto_ack=False)
    return channel

def fetch_link(response):
    """
    Gets full page url.
    Return the text of the wikipedia article.
    """
    html = response.text
    soup = BeautifulSoup(html, "html.parser")
    content_div = soup.find("div", id="mw-content-text")
    if not content_div:
        return ""
    article_content = content_div.get_text(separator="\n", strip=True)
    return article_content

def get_internal_links(response):
    """
    Gets full page url.
    Return set of all internal title pages links of a url page.
    """
    soup = BeautifulSoup(response.text, "html.parser")
    content = soup.find("div", id="mw-content-text")
    if not content:
        return set()
    title_links = set()
    for a in content.select("a[href^='/wiki/']"):
        href = a["href"]
        if ":" in href:
            continue
        path = urlparse(href).path
        page_title = path.split("/wiki/")[-1]
        title_links.add(page_title)
    return title_links

def flush_queues(channel):
    """
    Flush the in-queue Redis set and RabbitMQ Queue.
    """
    print("Flushing in-queue Redis set and RabbitMQ queue.")
    redis_db.flushdb()
    channel.queue_purge(RABBITMQ_QUEUE_NAME)
    print("Flush done.")

class MaxRedisLimitReached(Exception):
    pass

def fetch_parse(channel, method, properties, body): # TODO: Maybe split to 2 functions
    """
    Fetch & Parse Wikipedia page, gets the article content and the internal title links.
    For each title, if exist on RabbitMQ Queue / Redis In Queue Queue - skip, else - insert to them.
    Set url:article_content pair on Redis url_text_db and return to RabbitMQ Queue ACK.
    """
    try:
        base_url = "https://he.wikipedia.org/wiki/"
        # in_queue_name = 'in_queue_link_titles' # TODO Delete
        current_wiki_title = body.decode()
        full_link = base_url + current_wiki_title
        headers = {"User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:146.0) Gecko/20100101 Firefox/146.0"}
        redis_db.set(current_wiki_title, "Processing")
        response = requests.get(full_link, headers=headers, timeout=10)
        response.raise_for_status()
        article_content = fetch_link(response)
        title_links = get_internal_links(response)

        if redis_db.dbsize() >= 100_000: # TODO In real execution delete this limit
            print("Reached Redis limit, stopping crawler...")
            flush_queues(channel)
            raise MaxRedisLimitReached()

        for title in title_links:
            if not redis_db.exists(title):
                channel.basic_publish(exchange='', routing_key=RABBITMQ_QUEUE_NAME, body=title)
                redis_db.set(title, "In_Queue")
        save_article_to_disk(current_wiki_title, article_content)
        redis_db.set(current_wiki_title, "Done")
        channel.basic_ack(delivery_tag=method.delivery_tag)

    except MaxRedisLimitReached:
        channel.stop_consuming()
    except Exception as e:
        print("Error:", e)
        redis_db.set(current_wiki_title, "Error")
        channel.basic_nack(delivery_tag=method.delivery_tag, requeue=True)

def wiki_consumer(*args):
    """
    Create Wikipedia consumer.
    """
    channel = connect_rabbitmq()
    create_rabbitmq_queue(channel, RABBITMQ_QUEUE_NAME)
    channel = consume_rabbitmq(channel, RABBITMQ_QUEUE_NAME, fetch_parse)
    print("Waiting for messages...")
    match len(args):
        case 0:
            channel.start_consuming()
        case 1:
            channel.basic_publish(exchange='', routing_key=RABBITMQ_QUEUE_NAME, body=args[0])
            redis_db.set(args[0], "Queued")
            channel.start_consuming()
        case _:
            raise ValueError("Too many arguments inserted to wiki_consumer")

def main():
    pass

if __name__ == '__main__':
    main()