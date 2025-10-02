from collections import deque
from queue import Queue

# 스택의 활용1
stack = []
stack.append(1)
stack.append(2)
stack.append(3)
print("stack list pop:", stack.pop())  # 3
print("stack list pop:", stack.pop())  # 2
print("remaining:", stack)

# 스택의 활용2
st = deque()
st.append(1)
st.append(2)
st.append(3)
print("stack deque pop:", st.pop())
print("stack deque pop:", st.pop())
print("remaining:", st)

# 큐의 활용1
q = []
q.append(1)
q.append(2)
q.append(3)
# inefficient: pop(0)
print("queue list pop(0):", q.pop(0))
print("queue list pop(0):", q.pop(0))
print("remaining:", q)

# 큐의 활용2
q = deque()
q.append(1)
q.append(2)
q.append(3)
print("queue deque popleft:", q.popleft())
print("queue deque popleft:", q.popleft())
print("remaining:", q)

# 큐의 활용3
q = Queue()
q.put(1)
q.put(2)
q.put(3)
print("queue.Queue get:", q.get())
print("queue.Queue get:", q.get())
print("remaining internal queue (list):", list(q.queue))

# 텍을 활용한 BFS 구현
graph = {1: [2, 3], 2: [4, 5], 3: [], 4: [], 5: []}
q = deque([1])
visited = {1}
order = []
while q:
    node = q.popleft()
    order.append(node)
    for nb in graph[node]:
        if nb not in visited:
            visited.add(nb)
            q.append(nb)
print("BFS order:", order)

# 덱의 활용1
dq = deque()
dq.append(1)
dq.appendleft(2)
dq.append(3)
print("deque content:", dq)
print("pop right:", dq.pop())
print("pop left:", dq.popleft())
print("final:", dq)