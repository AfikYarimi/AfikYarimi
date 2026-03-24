import redis

# Reddis default port is 6379, it will not work on another port, unless I will change /etc/redis/redis.conf
r = redis.Redis(host='localhost', port=6379, decode_responses=True)

r.set("test_key", "Test Value")
print(r.get("test_key"))