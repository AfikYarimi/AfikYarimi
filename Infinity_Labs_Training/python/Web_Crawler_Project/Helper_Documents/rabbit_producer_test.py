import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost')) # Open TCP Socket, Def Port: 5672
channel = connection.channel()

channel.queue_declare(queue='test_queue') # Create queue named test_queue if not exist

channel.basic_publish(
    exchange='',
    routing_key='test_queue',
    body='This is a test message to test_queue'
)

print("Message sent")
connection.close()
