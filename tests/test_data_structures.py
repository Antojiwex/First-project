"""Unit tests for data_structures module."""

import pytest

from src.utils.data_structures import LinkedList, Queue, Stack


class TestStack:
    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek(self):
        s = Stack()
        s.push(42)
        assert s.peek() == 42
        assert s.size() == 1

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty() is True
        s.push(1)
        assert s.is_empty() is False

    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push(1)
        s.push(2)
        assert s.size() == 2

    def test_pop_empty(self):
        s = Stack()
        with pytest.raises(IndexError):
            s.pop()

    def test_peek_empty(self):
        s = Stack()
        with pytest.raises(IndexError):
            s.peek()

    def test_lifo_order(self):
        s = Stack()
        for i in range(5):
            s.push(i)
        result = [s.pop() for _ in range(5)]
        assert result == [4, 3, 2, 1, 0]


class TestQueue:
    def test_enqueue_and_dequeue(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert q.dequeue() == 1
        assert q.dequeue() == 2

    def test_front(self):
        q = Queue()
        q.enqueue(42)
        assert q.front() == 42
        assert q.size() == 1

    def test_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        q.enqueue(1)
        assert q.is_empty() is False

    def test_size(self):
        q = Queue()
        assert q.size() == 0
        q.enqueue(1)
        q.enqueue(2)
        assert q.size() == 2

    def test_dequeue_empty(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.dequeue()

    def test_front_empty(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.front()

    def test_fifo_order(self):
        q = Queue()
        for i in range(5):
            q.enqueue(i)
        result = [q.dequeue() for _ in range(5)]
        assert result == [0, 1, 2, 3, 4]


class TestLinkedList:
    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        ll.prepend(3)
        assert ll.to_list() == [3, 2, 1]

    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(1)
        assert ll.to_list() == [2, 3]

    def test_delete_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(2)
        assert ll.to_list() == [1, 3]

    def test_delete_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(3)
        assert ll.to_list() == [1, 2]

    def test_delete_not_found(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(ValueError):
            ll.delete(99)

    def test_delete_empty(self):
        ll = LinkedList()
        with pytest.raises(ValueError):
            ll.delete(1)

    def test_find_exists(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.find(2) is True

    def test_find_not_exists(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.find(99) is False

    def test_find_empty(self):
        ll = LinkedList()
        assert ll.find(1) is False

    def test_size(self):
        ll = LinkedList()
        assert ll.size() == 0
        ll.append(1)
        ll.append(2)
        assert ll.size() == 2
        ll.delete(1)
        assert ll.size() == 1

    def test_is_empty(self):
        ll = LinkedList()
        assert ll.is_empty() is True
        ll.append(1)
        assert ll.is_empty() is False

    def test_to_list_empty(self):
        ll = LinkedList()
        assert ll.to_list() == []
