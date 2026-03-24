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

redis_url_content_db = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
redis_in_queue_db = redis.Redis(host='localhost', port=6379, db=1, decode_responses=True)
rabbitmq_queue_name='Wiki_Links'

def connect_rabbitmq(ip='localhost'):
    """
    Connect to RabbitMQ Queue - TCP Socket, Default Port: 5672
    """
    connection = pika.BlockingConnection(pika.ConnectionParameters(ip))
    channel = connection.channel()
    return channel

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

def fetch_parse(channel, method, properties, body): # TODO: Maybe split to 2 functions
    """
    Fetch & Parse Wikipedia page, gets the article content and the internal title links.
    For each title, if exist on RabbitMQ Queue / Redis In Queue Queue - skip, else - insert to them.
    Set url:article_content pair on Redis url_text_db and return to RabbitMQ Queue ACK.
    """
    try:
        base_url = "https://he.wikipedia.org/wiki/"
        in_queue_name = 'in_queue_link_titles'
        current_wiki_title = body.decode()
        full_link = base_url + current_wiki_title
        headers = {"User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:146.0) Gecko/20100101 Firefox/146.0"}
        response = requests.get(full_link, headers=headers, timeout=10)
        response.raise_for_status()
        article_content = fetch_link(response)
        title_links = get_internal_links(response)

        for title in title_links:
            if not redis_url_content_db.exists(title) and not redis_in_queue_db.sismember(in_queue_name, title):
                channel.basic_publish(exchange='', routing_key=rabbitmq_queue_name, body=title)
                redis_in_queue_db.sadd(in_queue_name, title)
        redis_url_content_db.set(current_wiki_title, article_content)
        redis_in_queue_db.srem(in_queue_name, current_wiki_title)
        channel.basic_ack(delivery_tag=method.delivery_tag)
    except Exception as e:
        print("Error:", e)

def wiki_consumer():
    channel = connect_rabbitmq('localhost')
    channel = consume_rabbitmq(channel, rabbitmq_queue_name, fetch_parse)
    create_rabbitmq_queue(channel, rabbitmq_queue_name)
    print("Waiting for messages...")
    channel.basic_publish(exchange='', routing_key=rabbitmq_queue_name, body='ישראל')  # TODO Delete this, this line for testing
    channel.start_consuming()

def main():
    pass

if __name__ == '__main__':
    main()