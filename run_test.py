from myqueue import Stack, Queue

# 初始化 Stack 和 Queue
stack = Stack()
queue = Queue()

def show_menu():
    print("\n=== 操作面板 ===")
    print("1. Stack 操作")
    print("2. Queue 操作")
    print("3. 退出")
    return input("選擇操作 (1-3): ").strip()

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
            print(f"已推入: {item}")
        elif choice == '2':
            try:
                item = stack.pop()
                print(f"彈出: {item}")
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
            print(f"已入隊: {item}")
        elif choice == '2':
            try:
                item = queue.dequeue()
                print(f"出隊: {item}")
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