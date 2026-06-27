# Redis Integration in Django E-Commerce Application

## Objective

Integrate Redis into the Django E-Commerce project to improve:

* Performance
* Scalability
* Response Time
* Session Management
* Query Caching
* Page Caching
* Background Processing Support (Future Celery Integration)

---

# Table of Contents

1. Introduction to Redis
2. Why Redis in E-Commerce
3. Redis Installation
4. Verify Redis Installation
5. Install Django Redis Packages
6. Configure Redis in Django
7. Test Redis Connection
8. Implement Cache Framework
9. Product List Caching
10. Product Detail Caching
11. Category Caching
12. Query Caching
13. Cache Invalidation
14. Session Storage in Redis
15. Cache Decorators
16. Template Fragment Caching
17. Redis Monitoring
18. Redis Security
19. Redis Production Configuration
20. Common Issues
21. Best Practices
22. Future Redis Usage

---

# 1. Introduction to Redis

Redis stands for:

Redis = Remote Dictionary Server

Redis is:

* In-memory database
* Key-value store
* Extremely fast
* Used for caching
* Used for sessions
* Used for queues
* Used for pub/sub messaging

---

# 2. Why Redis in E-Commerce

Without Redis:

Request
→ Django
→ PostgreSQL
→ Django
→ Browser

Every request hits the database.

Problems:

* Slow response
* High database load
* Increased CPU usage

---

With Redis:

Request
→ Redis Cache
→ Browser

OR

Request
→ Redis Miss
→ PostgreSQL
→ Redis
→ Browser

Benefits:

* Faster page loads
* Reduced database load
* Better scalability

---

# 3. Redis Installation

## Windows

Download Redis:

https://github.com/tporadowski/redis/releases

Install Redis.

Start Redis Server:

```bash
redis-server
```

Open another terminal:

```bash
redis-cli
```

Test:

```bash
ping
```

Expected:

```text
PONG
```

---

## Ubuntu

```bash
sudo apt update

sudo apt install redis-server
```

Start service:

```bash
sudo systemctl start redis-server

sudo systemctl enable redis-server
```

Check:

```bash
redis-cli ping
```

Expected:

```text
PONG
```

---

# 4. Verify Redis Installation

Check version:

```bash
redis-server --version
```

Check running server:

```bash
redis-cli ping
```

Expected:

```text
PONG
```

---

# 5. Install Django Redis Packages

Activate virtual environment:

```bash
venv\Scripts\activate
```

Install:

```bash
pip install redis

pip install django-redis
```

Verify:

```bash
pip freeze
```

Expected:

```text
redis
django-redis
```

---

# 6. Configure Redis in Django

settings.py

```python
CACHES = {

    "default": {

        "BACKEND":
            "django_redis.cache.RedisCache",

        "LOCATION":
            "redis://127.0.0.1:6379/1",

        "OPTIONS": {

            "CLIENT_CLASS":
                "django_redis.client.DefaultClient",

        }

    }

}
```

---

# 7. Test Redis Connection

Open Django Shell:

```bash
python manage.py shell
```

Test:

```python
from django.core.cache import cache

cache.set(
    "test_key",
    "hello redis",
    timeout=60
)

cache.get("test_key")
```

Expected:

```text
hello redis
```

---

# 8. Implement Cache Framework

Import:

```python
from django.core.cache import cache
```

---

# 9. Product List Caching

Example:

```python
products = cache.get("products")
```

If cache miss:

```python
if not products:

    products = Product.objects.all()

    cache.set(
        "products",
        products,
        timeout=300
    )
```

Timeout:

```text
300 seconds
```

---

# 10. Product Detail Caching

Example:

```python
cache_key = f"product_{id}"

product = cache.get(cache_key)
```

If cache miss:

```python
if not product:

    product = Product.objects.get(
        id=id
    )

    cache.set(
        cache_key,
        product,
        timeout=300
    )
```

---

# 11. Category Caching

Example:

```python
categories = cache.get(
    "categories"
)
```

If cache miss:

```python
categories = Category.objects.all()

cache.set(
    "categories",
    categories,
    timeout=600
)
```

---

# 12. Query Caching

Expensive query:

```python
products = Product.objects.select_related(
    "category"
).all()
```

Cache:

```python
cache.set(
    "all_products",
    products,
    timeout=600
)
```

---

# 13. Cache Invalidation

Important Rule:

Whenever:

* Create Product
* Update Product
* Delete Product

Clear cache.

Example:

```python
cache.delete(
    "all_products"
)
```

Delete category cache:

```python
cache.delete(
    "categories"
)
```

Delete product cache:

```python
cache.delete(
    f"product_{product.id}"
)
```

---

# 14. Session Storage in Redis

Install:

```bash
pip install django-redis
```

settings.py

```python
SESSION_ENGINE =
    "django.contrib.sessions.backends.cache"

SESSION_CACHE_ALIAS =
    "default"
```

Now sessions stored in Redis.

Benefits:

* Faster login
* Faster authentication
* Reduced database writes

---

# 15. Cache Decorators

View caching:

```python
from django.views.decorators.cache import cache_page
```

Example:

```python
@cache_page(60 * 5)
def product_list(request):
    pass
```

Cache:

```text
5 minutes
```

---

# 16. Template Fragment Caching

Template:

```html
{% load cache %}

{% cache 300 sidebar %}

Sidebar Content

{% endcache %}
```

Benefits:

* Faster rendering
* Reduced database calls

---

# 17. Redis Monitoring

Open CLI:

```bash
redis-cli
```

Monitor:

```bash
monitor
```

See:

* GET
* SET
* DEL
* EXPIRE

operations in real time.

---

# 18. Redis Security

Production:

Never expose:

```text
6379
```

publicly.

Use:

```conf
requirepass StrongPassword
```

Inside:

```conf
redis.conf
```

---

# 19. Redis Production Configuration

Example:

```conf
maxmemory 512mb

maxmemory-policy allkeys-lru
```

Meaning:

Least recently used data removed automatically.

---

# 20. Common Issues

## Connection Refused

Cause:

Redis not running.

Solution:

```bash
redis-server
```

---

## Module Not Found

Cause:

Package missing.

Solution:

```bash
pip install redis

pip install django-redis
```

---

## Cache Not Updating

Cause:

Cache invalidation missing.

Solution:

```python
cache.delete(key)
```

after CRUD operations.

---

# 21. Best Practices

Always Cache:

* Product List
* Category List
* Product Detail
* Home Page Data

Do Not Cache:

* Payment Processing
* Cart Checkout
* Order Placement

These require fresh database transactions.

---

# 22. Future Redis Usage

After Redis setup, use Redis for:

## Celery

```text
Task Queue
```

Examples:

* Send Emails
* Order Confirmation
* SMS Notifications

---

## Rate Limiting

Prevent:

* API abuse
* Brute force attacks

---

## OTP Storage

Store OTP:

```text
5 minutes
```

expiration.

---

## Real-Time Analytics

Store:

* Product Views
* Search Count
* Trending Products

---

# Final Architecture

Django
│
├── PostgreSQL
│   ├── Users
│   ├── Products
│   ├── Orders
│   ├── Payments
│   └── Reviews
│
├── Redis
│   ├── Cache
│   ├── Sessions
│   ├── OTP
│   ├── Rate Limiting
│   └── Celery Broker
│
└── Future
├── RabbitMQ
├── Elasticsearch
├── Docker
└── MongoDB Analytics

---

# Completion Checklist

* [ ] Redis Installed
* [ ] Redis Running
* [ ] django-redis Installed
* [ ] Redis Connected
* [ ] Product Cache Added
* [ ] Category Cache Added
* [ ] Product Detail Cache Added
* [ ] Session Cache Added
* [ ] Cache Invalidation Added
* [ ] Template Cache Added
* [ ] Redis Monitoring Tested
* [ ] Production Settings Added
* [ ] Ready For Celery Integration
