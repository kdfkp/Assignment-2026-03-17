from myqueue import Stack, Queue

print("=== 自動執行完整過程演示 ===")

# Stack 自動操作
print("\n--- Stack 自動操作 ---")
stack = Stack()
stack_history = [("初始", f"為空 = {stack.is_empty()}")]

operations = [
    ("推入", "A"),
    ("推入", "B"),
    ("推入", "C"),
    ("彈出", None),
    ("推入", "D"),
    ("彈出", None),
    ("彈出", None),
    ("彈出", None)
]

for op, val in operations:
    if op == "推入":
        stack.push(val)
        result = f"大小={stack.size()}, 頂端={stack.top()}"
        print(f"{op} {val}: {result}")
        stack_history.append((f"{op} {val}", result))
    elif op == "彈出":
        try:
            item = stack.pop()
            result = f"彈出項目={item}, 大小={stack.size()}"
            if not stack.is_empty():
                result += f", 頂端={stack.top()}"
            else:
                result += ", 為空=True"
            print(f"{op}: {result}")
            stack_history.append((op, result))
        except IndexError:
            print("Stack 為空，無法彈出")
            break

    # 顯示完整列表和當前內容
    print("Stack 操作完整列表:")
    for i, (action, res) in enumerate(stack_history, 1):
        print(f"{i}. {action}: {res}")
    print(f"當前 Stack 內容: {stack.items}")
    print("-" * 40)

# Queue 自動操作
print("\n--- Queue 自動操作 ---")
queue = Queue()
queue_history = [("初始", f"為空 = {queue.is_empty()}")]

operations = [
    ("入隊", "X"),
    ("入隊", "Y"),
    ("入隊", "Z"),
    ("出隊", None),
    ("入隊", "W"),
    ("出隊", None),
    ("出隊", None),
    ("出隊", None)
]

for op, val in operations:
    if op == "入隊":
        queue.enqueue(val)
        result = f"大小={queue.size()}, 前端={queue.front()}"
        print(f"{op} {val}: {result}")
        queue_history.append((f"{op} {val}", result))
    elif op == "出隊":
        try:
            item = queue.dequeue()
            result = f"出隊項目={item}, 大小={queue.size()}"
            if not queue.is_empty():
                result += f", 前端={queue.front()}"
            else:
                result += ", 為空=True"
            print(f"{op}: {result}")
            queue_history.append((op, result))
        except IndexError:
            print("Queue 為空，無法出隊")
            break

    # 顯示完整列表和當前內容
    print("Queue 操作完整列表:")
    for i, (action, res) in enumerate(queue_history, 1):
        print(f"{i}. {action}: {res}")
    print(f"當前 Queue 內容: {queue.items}")
    print("-" * 40)

print("\n演示完成！")