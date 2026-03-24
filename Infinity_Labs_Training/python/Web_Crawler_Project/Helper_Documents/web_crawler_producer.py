"""
Web Crawler Producer
Author: Afik Yarimi
Description: #TODO
Infinity Labs R&D
"""

import pika

def connect_rabbitmq(ip='localhost'):
    connection = pika.BlockingConnection(pika.ConnectionParameters(ip))  # Open TCP Socket, Def Port: 5672
    channel = connection.channel()
    return channel

def create_rabbitmq_queue(channel, queue_name):
    channel.queue_declare(queue=queue_name)  # Create queue named test_queue if not exist
    return channel

def send_rabbitmq_message(channel, queue_name, message):
    channel.basic_publish(
        exchange='',
        routing_key=queue_name,
        body=message
    )

def main():
    channel = connect_rabbitmq()
    channel = create_rabbitmq_queue(channel, "Wiki_Links")
    send_rabbitmq_message(channel, "Wiki_Links", "Wiki Test")
    channel.close()

if __name__ == '__main__':
    main()