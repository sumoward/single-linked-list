"""Doubly linked list with constant-time edits around a node.

Original implementation by Brian Ward (2014).
"""


class Double_Linked_List:
    """A doubly linked list with forward and reverse value iteration."""

    class _Node:
        def __init__(self, store, next_node, previous_node, owner):
            self.store = store
            self.next = next_node
            self.previous = previous_node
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

    def __reversed__(self):
        node = self.tail
        while node is not None:
            yield node.store
            node = node.previous

    def __str__(self):
        return "[" + "".join(" " + str(value) for value in self) + " ]"

    def isEmpty(self):
        return not self

    def _require_node(self, node):
        if not isinstance(node, self._Node) or node._owner is not self._owner:
            raise ValueError("node does not belong to this list")

    def _insert_between(self, store, previous, following):
        new_node = self._Node(store, following, previous, self._owner)
        if previous is None:
            self.head = new_node
        else:
            previous.next = new_node
        if following is None:
            self.tail = new_node
        else:
            following.previous = new_node
        self.length += 1
        return new_node

    def insert_node(self, store, node):
        """Insert a value after an existing node and return the new node."""
        self._require_node(node)
        return self._insert_between(store, node, node.next)

    def insert_start_of_list(self, store):
        """Prepend a value and return its node."""
        return self._insert_between(store, None, self.head)

    def insert_end_of_list(self, store):
        """Append a value and return its node."""
        return self._insert_between(store, self.tail, None)

    def _unlink(self, node):
        if node.previous is None:
            self.head = node.next
        else:
            node.previous.next = node.next
        if node.next is None:
            self.tail = node.previous
        else:
            node.next.previous = node.previous
        node.next = node.previous = None
        node._owner = None
        self.length -= 1

    def remove_following_node(self, node):
        """Remove the node after an existing node."""
        self._require_node(node)
        if node.next is None:
            raise IndexError("no node follows this node")
        self._unlink(node.next)

    def remove_previous_node(self, node):
        """Remove the node before an existing node."""
        self._require_node(node)
        if node.previous is None:
            raise IndexError("no node precedes this node")
        self._unlink(node.previous)

    def remove_start_of_list(self):
        """Remove the first node."""
        if self.head is None:
            raise IndexError("cannot remove from an empty list")
        self._unlink(self.head)

    def find_value(self, value):
        """Return the first node equal to value, or None if it is absent."""
        node = self.head
        while node is not None:
            if node.store == value:
                return node
            node = node.next
        return None
