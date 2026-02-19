"""
Simple producer to generate test clickstream data for the consumer.
"""

import json
import time
import random
from datetime import datetime
from kafka import KafkaProducer

def main():
    # Create Kafka producer
    producer = KafkaProducer(
        bootstrap_servers=['localhost:9092'],
        value_serializer=lambda x: json.dumps(x).encode('utf-8')
    )
    
    # Sample data
    user_ids = [f"user_{i}" for i in range(1, 11)]
    product_ids = ["501", "502", "503", "504", "505"]
    events = ["view", "click", "purchase"]
    
    print("Sending sample clickstream data...")
    print("Press Ctrl+C to stop")
    
    try:
        message_count = 0
        while True:
            # Generate sample message
            message = {
                "user_id": random.choice(user_ids),
                "timestamp": datetime.now().isoformat(),
                "event": random.choice(events),
                "product_id": random.choice(product_ids)
            }
            
            # Send to Kafka
            producer.send('clickstream', value=message)
            message_count += 1
            
            print(f"Message {message_count}: {message}")
            time.sleep(1)  # Send message every second
            
    except KeyboardInterrupt:
        print("\nStopping producer...")
    finally:
        producer.close()

if __name__ == "__main__":
    main()