# Linked lists in Python

Two small, dependency-free implementations for learning how linked-list nodes
are connected. Use Python 3.10 or later and run the examples from the repository
root. For ordinary queues and stacks, prefer Python's `collections.deque`.

## Singly linked list

```python
from single_linked_lists import Single_Linked_List

items = Single_Linked_List()
first = items.insert_end_of_list("a")
items.insert_end_of_list("c")
items.insert_node("b", first)  # Insert after an existing node.
assert list(items) == ["a", "b", "c"]

items.reverse_list_iterative()
assert list(items) == ["c", "b", "a"]
items.recursive_algo()
assert list(items) == ["a", "b", "c"]

assert items.find_value("b").store == "b"
assert items.find_value("missing") is None
```

Both reversal methods work in place and take O(n) time. The iterative method uses
O(1) extra space. The recursive method uses O(n) stack space and raises
`RecursionError` without changing the list if Python's recursion limit is
exceeded; use the iterative method for long lists.

## Doubly linked list

```python
from double_linked_lists import Double_Linked_List

items = Double_Linked_List()
last = items.insert_end_of_list("b")
items.insert_start_of_list("a")
assert list(reversed(items)) == ["b", "a"]

items.remove_previous_node(last)
assert list(items) == ["b"]
```

## Operation contracts

- Insertions return a node handle. Both lists support `len(items)`, forward
  iteration over values, and `find_value(value)`, which returns the first
  matching node or `None`.
- Endpoint insertion, head removal, and insertion or removal next to a known
  node take O(1) time. Searching and traversing take O(n) time.
- Removing from an empty list or removing a neighbor that does not exist raises
  `IndexError`. Passing a foreign or already removed node to a relative
  insertion or removal raises `ValueError` without changing either list.
- Node handles expose the stored value as `store`. Treat links (`next`,
  `previous`) and list bookkeeping (`head`, `tail`, `length`) as read-only.

## Tests and lint

```sh
python -m unittest discover -v
python -m pip install ruff==0.15.9
python -m ruff check
```

## Documentation

- [Wiki seed pages](wiki/Home.md) in this repository (to be published to the GitHub wiki)
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Code of conduct](CODE_OF_CONDUCT.md)

## Licence

MIT — see [LICENSE](LICENSE).
