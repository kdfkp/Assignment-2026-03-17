class Stack:
    def __init__(self):
        self.items = []  # 使用列表儲存堆疊元素

    def is_empty(self):
        return len(self.items) == 0  # 檢查是否為空

    def push(self, item):
        self.items.append(item)  # 將項目推入堆疊頂端

    def pop(self):
        if self.is_empty():
            raise IndexError("從空堆疊彈出")  # 拋出錯誤
        return self.items.pop()  # 從堆疊頂端移除並返回

    def top(self):
        if self.is_empty():
            raise IndexError("從空堆疊查看頂端")  # 拋出錯誤
        return self.items[-1]  # 返回堆疊頂端元素

    def size(self):
        return len(self.items)  # 返回堆疊大小

# 堆疊操作時間複雜度分析：
# - is_empty(): O(1) - 檢查長度
# - push(item): O(1) - 列表 append
# - pop(): O(1) - 列表 pop
# - top(): O(1) - 存取最後一個元素
# - size(): O(1) - 返回長度

# 堆疊是後進先出 (LIFO) 結構，所有操作都很高效。

class Queue:
    def __init__(self):
        self.items = []  # 使用列表儲存隊列元素

    def is_empty(self):
        return len(self.items) == 0  # 檢查是否為空

    def enqueue(self, item):
        self.items.append(item)  # 將項目加入隊列尾端

    def dequeue(self):
        if self.is_empty():
            raise IndexError("從空隊列出隊")  # 拋出錯誤
        return self.items.pop(0)  # 從隊列前端移除並返回

    def size(self):
        return len(self.items)  # 返回隊列大小

    def front(self):
        if self.is_empty():
            raise IndexError("從空隊列查看前端")  # 拋出錯誤
        return self.items[0]  # 返回隊列前端元素

# 時間複雜度分析：
# - is_empty(): O(1) - 檢查長度
# - enqueue(item): O(1) - 列表 append
# - dequeue(): O(n) - 列表 pop(0) 需要移動元素
# - size(): O(1) - 返回長度
# - front(): O(1) - 存取第一個元素

# 此實作使用單一列表，簡單但 dequeue 效率較低。

def demo_operations():
    print("=== 完整操作演示與結果列表 ===")
    
    # Stack 演示
    print("\n--- Stack 操作演示 ---")
    stack = Stack()
    stack_history = []
    
    print("初始狀態: 為空 =", stack.is_empty())
    stack_history.append(("初始", f"為空 = {stack.is_empty()}"))
    
    operations = [
        ("推入", 1),
        ("推入", 2),
        ("推入", 3),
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
            item = stack.pop()
            result = f"彈出項目={item}, 大小={stack.size()}"
            if not stack.is_empty():
                result += f", 頂端={stack.top()}"
            else:
                result += ", 為空=True"
            print(f"{op}: {result}")
            stack_history.append((op, result))
    
    print("\nStack 操作完整列表:")
    for i, (action, result) in enumerate(stack_history, 1):
        print(f"{i}. {action}: {result}")
    
    # Queue 演示
    print("\n--- Queue 操作演示 ---")
    queue = Queue()
    queue_history = []
    
    print("初始狀態: 為空 =", queue.is_empty())
    queue_history.append(("初始", f"為空 = {queue.is_empty()}"))
    
    operations = [
        ("入隊", 1),
        ("入隊", 2),
        ("入隊", 3),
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
            item = queue.dequeue()
            result = f"出隊項目={item}, 大小={queue.size()}"
            if not queue.is_empty():
                result += f", 前端={queue.front()}"
            else:
                result += ", 為空=True"
            print(f"{op}: {result}")
            queue_history.append((op, result))
    
    print("\nQueue 操作完整列表:")
    for i, (action, result) in enumerate(queue_history, 1):
        print(f"{i}. {action}: {result}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo_operations()
    else:
        # 初始化 Stack 和 Queue
        stack = Stack()
        queue = Queue()
        stack_history = [("初始", f"為空 = {stack.is_empty()}")]
        queue_history = [("初始", f"為空 = {queue.is_empty()}")]

        def show_menu():
            print("\n=== 操作面板 ===")
            print("1. Stack 操作")
            print("2. Queue 操作")
            print("3. 退出")
            return input("選擇操作 (1-3): ").strip()

        def print_history(data_structure, history):
            print(f"\n{data_structure} 操作完整列表:")
            for i, (action, result) in enumerate(history, 1):
                print(f"{i}. {action}: {result}")
            # 新增顯示當前內容
            if data_structure == "Stack":
                print(f"當前 Stack 內容: {stack.items}")
            elif data_structure == "Queue":
                print(f"當前 Queue 內容: {queue.items}")

        def stack_menu():
            while True:
                print("\n--- Stack 操作 ---")
                print("1. 推入 (push)")
                print("2. 彈出 (pop)")
                print("3. 查看頂端 (top)")
                print("4. 檢查是否為空")
                print("5. 獲取大小")
                print("6. 返回主選單")
                choice = input("選擇操作 (1-6): ").strip()

                if choice == '1':
                    item = input("輸入要推入的項目: ").strip()
                    stack.push(item)
                    result = f"大小={stack.size()}, 頂端={stack.top()}"
                    print(f"已推入: {item} -> {result}")
                    stack_history.append((f"推入 {item}", result))
                    print_history("Stack", stack_history)
                elif choice == '2':
                    try:
                        item = stack.pop()
                        result = f"彈出項目={item}, 大小={stack.size()}"
                        if not stack.is_empty():
                            result += f", 頂端={stack.top()}"
                        else:
                            result += ", 為空=True"
                        print(f"彈出: {item} -> {result}")
                        stack_history.append(("彈出", result))
                        print_history("Stack", stack_history)
                    except IndexError:
                        print("Stack 為空，無法彈出")
                elif choice == '3':
                    try:
                        item = stack.top()
                        print(f"頂端: {item}")
                    except IndexError:
                        print("Stack 為空")
                elif choice == '4':
                    print(f"是否為空: {stack.is_empty()}")
                elif choice == '5':
                    print(f"大小: {stack.size()}")
                elif choice == '6':
                    break
                else:
                    print("無效選擇，請重新輸入")

        def queue_menu():
            while True:
                print("\n--- Queue 操作 ---")
                print("1. 入隊 (enqueue)")
                print("2. 出隊 (dequeue)")
                print("3. 查看前端 (front)")
                print("4. 檢查是否為空")
                print("5. 獲取大小")
                print("6. 返回主選單")
                choice = input("選擇操作 (1-6): ").strip()

                if choice == '1':
                    item = input("輸入要入隊的項目: ").strip()
                    queue.enqueue(item)
                    result = f"大小={queue.size()}, 前端={queue.front()}"
                    print(f"已入隊: {item} -> {result}")
                    queue_history.append((f"入隊 {item}", result))
                    print_history("Queue", queue_history)
                elif choice == '2':
                    try:
                        item = queue.dequeue()
                        result = f"出隊項目={item}, 大小={queue.size()}"
                        if not queue.is_empty():
                            result += f", 前端={queue.front()}"
                        else:
                            result += ", 為空=True"
                        print(f"出隊: {item} -> {result}")
                        queue_history.append(("出隊", result))
                        print_history("Queue", queue_history)
                    except IndexError:
                        print("Queue 為空，無法出隊")
                elif choice == '3':
                    try:
                        item = queue.front()
                        print(f"前端: {item}")
                    except IndexError:
                        print("Queue 為空")
                elif choice == '4':
                    print(f"是否為空: {queue.is_empty()}")
                elif choice == '5':
                    print(f"大小: {queue.size()}")
                elif choice == '6':
                    break
                else:
                    print("無效選擇，請重新輸入")

        # 主程式
        while True:
            choice = show_menu()
            if choice == '1':
                stack_menu()
            elif choice == '2':
                queue_menu()
            elif choice == '3':
                print("退出程式")
                break
            else:
                print("無效選擇，請重新輸入")
