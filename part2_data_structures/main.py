from arrays import Array, Matrix
from stack_queue import Stack, Queue
from linked_list import LinkedList


def test_array():
    print("===== Testing Array =====")
    arr = Array(10)

    arr.insert(0, 5)
    arr.insert(1, 10)
    arr.insert(2, 15)
    arr.insert(1, 7)  # insert in middle

    print("Array after inserts:", arr)

    arr.delete(2)
    print("Array after delete:", arr)

    print("Element at index 1:", arr.get(1))
    print()


def test_matrix():
    print("===== Testing Matrix =====")
    matrix = Matrix(3, 3)

    matrix.set(0, 0, 1)
    matrix.set(1, 1, 5)
    matrix.set(2, 2, 9)

    print(matrix)
    print()


def test_stack():
    print("===== Testing Stack =====")
    stack = Stack()

    stack.push(10)
    stack.push(20)
    stack.push(30)

    print("Stack:", stack)
    print("Pop:", stack.pop())
    print("Stack after pop:", stack)
    print()


def test_queue():
    print("===== Testing Queue =====")
    queue = Queue()

    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)

    print("Queue:", queue)
    print("Dequeue:", queue.dequeue())
    print("Queue after dequeue:", queue)
    print()


def test_linked_list():
    print("===== Testing Linked List =====")
    ll = LinkedList()

    ll.insert_at_end(10)
    ll.insert_at_end(20)
    ll.insert_at_beginning(5)
    ll.insert_at_end(30)

    print("Linked List:", ll)

    ll.delete(20)
    print("Linked List after deleting 20:", ll)
    print()


def main():
    print("===================================")
    print(" Part 2: Elementary Data Structures")
    print("===================================\n")

    test_array()
    test_matrix()
    test_stack()
    test_queue()
    test_linked_list()


if __name__ == "__main__":
    main()
