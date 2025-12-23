"""
Kafka client wrapper for message validation.

This module provides utilities to produce and consume Kafka messages,
allowing integration tests to verify event-driven architectures.

Example:
    >>> from framework.integrations.kafka_client import KafkaClient
    >>> kafka = KafkaClient('localhost:9092')
    >>> kafka.send_message('test-topic', {'event': 'login'})
"""

from kafka import KafkaProducer, KafkaConsumer
import json
from typing import Dict, Any, List, Optional
from framework.utilities.logger import log


class KafkaClientWrapper:
    """
    Wrapper for Kafka messaging operations.
    
    Provides simplified methods for producing and consuming JSON messages.
    
    Attributes:
        bootstrap_servers (str): Kafka bootstrap server address
    """

    def __init__(self, bootstrap_servers: str = 'localhost:9092'):
        """
        Initialize Kafka client.
        
        Args:
            bootstrap_servers: Comma-separated list of broker addresses
        """
        self.bootstrap_servers = bootstrap_servers
        self.producer = None
        
        log.info(f"Initialized Kafka client with servers: {bootstrap_servers}")

    def _get_producer(self):
        """Lazy initialization of producer."""
        if not self.producer:
            self.producer = KafkaProducer(
                bootstrap_servers=self.bootstrap_servers,
                value_serializer=lambda v: json.dumps(v).encode('utf-8')
            )
        return self.producer

    def send_message(self, topic: str, message: Dict[str, Any]) -> None:
        """
        Send JSON message to Kafka topic.
        
        Args:
            topic: Topic name
            message: Dictionary to send as JSON
            
        Example:
            >>> kafka.send_message('orders', {'id': 123, 'status': 'NEW'})
        """
        try:
            producer = self._get_producer()
            future = producer.send(topic, message)
            # Wait for confirmation
            record_metadata = future.get(timeout=10)
            log.info(f"Message sent to {topic} partition {record_metadata.partition} offset {record_metadata.offset}")
        except Exception as e:
            log.error(f"Failed to send Kafka message: {e}")
            raise

    def consume_messages(self, topic: str, timeout_ms: int = 5000, 
                        max_records: int = 10) -> List[Dict[str, Any]]:
        """
        Consume messages from a topic.
        
        Args:
            topic: Topic name
            timeout_ms: Wait timeout in milliseconds
            max_records: Maximum number of records to consume
            
        Returns:
            List of message values (dictionaries)
        """
        log.info(f"Consuming from {topic} (timeout={timeout_ms}ms)")
        consumer = KafkaConsumer(
            topic,
            bootstrap_servers=self.bootstrap_servers,
            auto_offset_reset='earliest',
            enable_auto_commit=True,
            group_id='test-group',
            value_deserializer=lambda x: json.loads(x.decode('utf-8')),
            consumer_timeout_ms=timeout_ms
        )
        
        messages = []
        for message in consumer:
            messages.append(message.value)
            if len(messages) >= max_records:
                break
                
        consumer.close()
        log.info(f"Consumed {len(messages)} messages")
        return messages


__all__ = ['KafkaClientWrapper']
