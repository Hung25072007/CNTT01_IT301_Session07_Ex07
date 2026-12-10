
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_first(self, code):
        node = Node(code)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head = node
        self.size += 1

    def add_last(self, code):
        node = Node(code)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def find(self, code):
        current = self.head
        position = 0

        while current is not None:
            if current.value == code:
                return position
            current = current.next
            position += 1

        return None

    def to_text(self):
        parts = []
        current = self.head

        while current is not None:
            parts.append(current.value)
            current = current.next

        return " -> ".join(parts + ["None"])


def append_all(target, source):
    added = 0
    current = source.head

    while current is not None:
        if target.find(current.value) is None:
            target.add_last(current.value)
            added += 1

        current = current.next

    return added


mine = Playlist()
for code in ["ZM001", "ZM002", "ZM003"]:
    mine.add_last(code)

shared = Playlist()
for code in ["ZM003", "ZM004", "ZM005"]:
    shared.add_last(code)

print("Số bài đã thêm:", append_all(mine, shared))
print("Danh sách của tôi:", mine.to_text())
print("Số bài:", mine.size, "| bài cuối:", mine.tail.value)

shared.add_last("ZM006")

print("Danh sách của bạn:", shared.to_text())
print("Danh sách của tôi:", mine.to_text())

new_list = Playlist()

print("Số bài đã thêm vào danh sách mới:", append_all(new_list, shared))
print("Danh sách mới:", new_list.to_text())
