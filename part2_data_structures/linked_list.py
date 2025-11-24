class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, value):
        new_node = Node(value)

        if not self.head:
            self.head = new_node
            return

        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new_node

    def insert_at_beginning(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def delete(self, value):
        if not self.head:
            return

        if self.head.value == value:
            self.head = self.head.next
            return

        cur = self.head
        while cur.next and cur.next.value != value:
            cur = cur.next

        if cur.next:
            cur.next = cur.next.next

    def traverse(self):
        cur = self.head
        values = []
        while cur:
            values.append(cur.value)
            cur = cur.next
        return values

    def __str__(self):
        return " -> ".join(str(v) for v in self.traverse())
