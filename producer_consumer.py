"""
producer_consumer.py
--------------------

This module implements a classic producer–consumer pattern using Python's
``threading`` primitives. A ``Producer`` thread reads items from a source
container and places them into a shared queue. A ``Consumer`` thread
removes items from the queue and stores them in a destination container.

The implementation demonstrates thread synchronization and communication
using a custom blocking queue backed by a ``threading.Condition``. The
producer signals the consumer when new items are available, and the
consumer waits when the queue is empty. A ``None`` sentinel value is
used to indicate the end of the stream.

Usage:

    from producer_consumer import run_producer_consumer

    source = [1, 2, 3, 4, 5]
    destination = run_producer_consumer(source)
    print(destination)  # [1, 2, 3, 4, 5]

The ``run_producer_consumer`` function coordinates the threads and
returns the destination container once processing is complete.
"""

from __future__ import annotations

import threading
from dataclasses import dataclass, field
from typing import Generic, Optional, TypeVar, List

T = TypeVar("T")


class BlockingQueue(Generic[T]):
    """A thread-safe blocking queue implemented with a Condition.

    This queue has an internal list to store items. The ``put`` method
    appends items to the list and notifies waiting threads. The ``get``
    method waits until an item is available, then pops it from the front.

    This implementation is intentionally simple to illustrate the
    mechanics of wait/notify without relying on the built-in
    ``queue.Queue``.
    """

    def __init__(self) -> None:
        self._items: List[T] = []
        self._condition = threading.Condition()

    def put(self, item: T) -> None:
        """Insert an item into the queue and notify a waiting consumer."""
        with self._condition:
            self._items.append(item)
            # Notify one waiting thread that a new item is available
            self._condition.notify()

    def get(self) -> T:
        """Remove and return an item from the queue, blocking if empty."""
        with self._condition:
            # Wait until an item is available
            while not self._items:
                self._condition.wait()
            return self._items.pop(0)

    def __len__(self) -> int:
        return len(self._items)


@dataclass
class Producer(Generic[T]):
    """Producer thread that reads from a source container and enqueues items."""

    source: List[T]
    queue: BlockingQueue[Optional[T]]
    sentinel: Optional[T] = None
    thread: threading.Thread = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self.thread = threading.Thread(target=self._run, daemon=True, name="ProducerThread")

    def start(self) -> None:
        """Start the producer thread."""
        self.thread.start()

    def join(self) -> None:
        """Wait for the producer thread to finish."""
        self.thread.join()

    def _run(self) -> None:
        """Internal method executed by the producer thread."""
        for item in self.source:
            self.queue.put(item)
        # Signal that no more items will be produced
        self.queue.put(self.sentinel)


@dataclass
class Consumer(Generic[T]):
    """Consumer thread that dequeues items and stores them in a destination container."""

    destination: List[T]
    queue: BlockingQueue[Optional[T]]
    sentinel: Optional[T] = None
    thread: threading.Thread = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self.thread = threading.Thread(target=self._run, daemon=True, name="ConsumerThread")

    def start(self) -> None:
        """Start the consumer thread."""
        self.thread.start()

    def join(self) -> None:
        """Wait for the consumer thread to finish."""
        self.thread.join()

    def _run(self) -> None:
        """Internal method executed by the consumer thread."""
        while True:
            item = self.queue.get()
            if item is self.sentinel:
                # Put the sentinel back so other consumers (if any) can stop
                self.queue.put(self.sentinel)
                break
            self.destination.append(item)  # process the item


def run_producer_consumer(source: List[T]) -> List[T]:
    """Run the producer-consumer pipeline on a given source list.

    Creates a ``BlockingQueue``, a ``Producer`` to read from ``source`` and
    enqueue items, and a ``Consumer`` to dequeue items and append them to
    a destination list. A ``None`` sentinel is used to signal completion.

    Args:
        source: The list of items to transfer.

    Returns:
        A list containing all items from ``source`` in the same order.
    """
    queue: BlockingQueue[Optional[T]] = BlockingQueue()
    destination: List[T] = []
    sentinel: Optional[T] = None
    producer = Producer(source=source, queue=queue, sentinel=sentinel)
    consumer = Consumer(destination=destination, queue=queue, sentinel=sentinel)
    # Start threads
    producer.start()
    consumer.start()
    # Wait for completion
    producer.join()
    consumer.join()
    return destination