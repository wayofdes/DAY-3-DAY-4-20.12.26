class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


head = Node(2)
head = Node(1, head)
tail = head
while tail.next:
    tail = tail.next
tail.next = Node(4)
tail.next = Node(3, tail.next)
values = []
while head:
    values.append(head.value)
    head = head.next
print(values)
