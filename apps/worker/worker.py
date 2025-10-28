"""
Background Worker for asynchronous tasks
"""

import os
import sys
from redis import Redis
from rq import Worker, Queue, Connection
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add API app to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../api'))

from app.core.config import settings
from app.core.logging import logger
from tasks import *  # Import all tasks


def start_worker():
    """Start the RQ worker"""
    
    logger.info("Starting worker...")
    logger.info(f"Redis URL: {settings.REDIS_URL}")
    logger.info(f"Queues: {settings.WORKER_QUEUES}")
    
    # Connect to Redis
    redis_conn = Redis.from_url(settings.REDIS_URL)
    
    # Get queue names
    queue_names = [q.strip() for q in settings.WORKER_QUEUES.split(',')]
    
    # Create queues
    queues = [Queue(name, connection=redis_conn) for name in queue_names]
    
    logger.info(f"Worker listening on queues: {queue_names}")
    
    # Start worker
    with Connection(redis_conn):
        worker = Worker(queues, connection=redis_conn)
        worker.work(with_scheduler=True)


if __name__ == '__main__':
    try:
        start_worker()
    except KeyboardInterrupt:
        logger.info("Worker stopped by user")
    except Exception as e:
        logger.error(f"Worker error: {e}")
        sys.exit(1)

