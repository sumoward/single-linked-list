"""Singly linked list with iterative and recursive reversal.

Original implementation by Brian Ward (2014).
"""


class Single_Linked_List:
    """A singly linked list with constant-time endpoint insertion."""

    class _Node:
        def __init__(self, store, next_node, owner):
            self.store = store
            self.next = next_node
            self._owner = owner

        def __str__(self):
            return str(self.store)

    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
        self._owner = object()

    def __len__(self):
        return self.length

    def __iter__(self):
        node = self.head
        while node is not None:
            yield node.store
            node = node.next

    def __str__(self):
        return "[" + "".join(" " + str(value) for value in self) + " ]"

    def isEmpty(self):
        return not self

    def _require_node(self, node):
        if not isinstance(node, self._Node) or node._owner is not self._owner:
            raise ValueError("node does not belong to this list")

    def insert_node(self, store, node):
        """Insert a value after an existing node and return the new node."""
        self._require_node(node)
        new_node = self._Node(store, node.next, self._owner)
        node.next = new_node
        if node is self.tail:
            self.tail = new_node
        self.length += 1
        return new_node

    def insert_start_of_list(self, store):
        """Prepend a value and return its node."""
        new_node = self._Node(store, self.head, self._owner)
        self.head = new_node
        if self.tail is None:
            self.tail = new_node
        self.length += 1
        return new_node

    def insert_end_of_list(self, store):
        """Append a value and return its node."""
        if self.tail is None:
            return self.insert_start_of_list(store)
        return self.insert_node(store, self.tail)

    def _unlink(self, node, previous):
        if previous is None:
            self.head = node.next
        else:
            previous.next = node.next
        if node is self.tail:
            self.tail = previous
        node.next = None
        node._owner = None
        self.length -= 1

    def remove_following_node(self, node):
        """Remove the node after an existing node."""
        self._require_node(node)
        if node.next is None:
            raise IndexError("no node follows this node")
        self._unlink(node.next, node)

    def remove_start_of_list(self):
        """Remove the first node."""
        if self.head is None:
            raise IndexError("cannot remove from an empty list")
        self._unlink(self.head, None)

    def reverse_list_iterative(self):
        """Reverse the list in place using constant extra space."""
        previous = None
        node = self.head
        while node is not None:
            next_node = node.next
            node.next = previous
            previous, node = node, next_node
        self.head, self.tail = previous, self.head

    def recursive_algo(self):
        """Reverse in place recursively, leaving the list intact on RecursionError."""
        if self.head is not None:
            self.head, self.tail = self._reverse_recursive(self.head), self.head

    @staticmethod
    def _reverse_recursive(node):
        next_node = node.next
        if next_node is None:
            return node
        head = Single_Linked_List._reverse_recursive(next_node)
        next_node.next = node
        node.next = None
        return head

    def find_value(self, value):
        """Return the first node equal to value, or None if it is absent."""
        node = self.head
        while node is not None:
            if node.store == value:
                return node
            node = node.next
        return None
