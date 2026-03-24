import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost')) # Open TCP Socket, Def Port: 5672
channel = connection.channel()

channel.queue_declare(queue='test_queue') # Create queue named test_queue if not exist

def callback(ch, method, properties, body):
    print("Received:", body.decode())

channel.basic_consume(
    queue='test_queue',
    on_message_callback=callback,
    auto_ack=False # If consumer crashes, message is re-queued.
)

print("Waiting for messages...")
channel.start_consuming()