# ========================================================
#      DEQUE (DOUBLE ENDED QUEUE) - BASIC TO ADVANCED
# ========================================================

# Deque = Double Ended Queue
#
# A deque allows insertion and deletion
# from BOTH the front and rear.
#
# Python provides deque in:
#
# from collections import deque
#
# Applications:
# - Queue
# - Stack
# - Browser History
# - Undo / Redo
# - Sliding Window Algorithms
#
# ========================================================

from collections import deque

# ========================================================
#               CREATE DEQUE
# ========================================================

dq = deque()

print("Empty Deque:")
print(dq)

# ========================================================
#               ADD ELEMENTS
# ========================================================

dq.append("Python")
dq.append("Java")
dq.append("PHP")

print("\nAfter append():")
print(dq)

# ========================================================
#           ADD ELEMENT AT FRONT
# ========================================================

dq.appendleft("C++")

print("\nAfter appendleft():")
print(dq)

# ========================================================
#           REMOVE FROM REAR
# ========================================================

removed = dq.pop()

print("\nRemoved from Rear:")
print(removed)

print(dq)

# ========================================================
#           REMOVE FROM FRONT
# ========================================================

removed = dq.popleft()

print("\nRemoved from Front:")
print(removed)

print(dq)

# ========================================================
#           ACCESS ELEMENTS
# ========================================================

print("\nFirst Element:")
print(dq[0])

print("\nLast Element:")
print(dq[-1])

# ========================================================
#               DEQUE LENGTH
# ========================================================

print("\nDeque Length:")
print(len(dq))

# ========================================================
#               INSERT ELEMENT
# ========================================================

dq.insert(1, "JavaScript")

print("\nAfter Insert:")
print(dq)

# ========================================================
#               REMOVE ELEMENT
# ========================================================

dq.remove("Java")

print("\nAfter Remove:")
print(dq)

# ========================================================
#               COUNT ELEMENT
# ========================================================

dq.append("Python")

print("\nCount of Python:")
print(dq.count("Python"))

# ========================================================
#               REVERSE DEQUE
# ========================================================

dq.reverse()

print("\nReversed Deque:")
print(dq)

# ========================================================
#               ROTATE DEQUE
# ========================================================

dq.rotate(1)

print("\nRotate Right by 1:")
print(dq)

dq.rotate(-1)

print("\nRotate Left by 1:")
print(dq)

# ========================================================
#               CLEAR DEQUE
# ========================================================

temp = deque([1, 2, 3])

temp.clear()

print("\nAfter Clear:")
print(temp)

# ========================================================
#           DEQUE AS STACK
# ========================================================

stack = deque()

stack.append(10)
stack.append(20)
stack.append(30)

print("\nStack:")
print(stack)

print("Pop:", stack.pop())

print(stack)

# ========================================================
#           DEQUE AS QUEUE
# ========================================================

queue = deque()

queue.append("Customer 1")
queue.append("Customer 2")
queue.append("Customer 3")

print("\nQueue:")
print(queue)

print("Served:", queue.popleft())

print(queue)

# ========================================================
#           LOOP THROUGH DEQUE
# ========================================================

print("\nLoop Through Deque:")

for item in queue:

    print(item)

# ========================================================
#           REAL WORLD EXAMPLE
#           BROWSER HISTORY
# ========================================================

history = deque()

history.append("Google")
history.append("YouTube")
history.append("GitHub")

print("\nBrowser History:")
print(history)

history.pop()

print("\nAfter Back Button:")
print(history)

# ========================================================
#           REAL WORLD EXAMPLE
#               UNDO / REDO
# ========================================================

actions = deque()

actions.append("Type A")
actions.append("Type B")
actions.append("Type C")

print("\nActions:")
print(actions)

undo = actions.pop()

print("Undo:", undo)

print(actions)

# ========================================================
#           MAX LENGTH DEQUE
# ========================================================

recent_files = deque(maxlen=3)

recent_files.append("File1")
recent_files.append("File2")
recent_files.append("File3")

print("\nRecent Files:")
print(recent_files)

recent_files.append("File4")

print("\nAfter Adding File4:")
print(recent_files)

# Oldest item is automatically removed

# ========================================================
#           SLIDING WINDOW EXAMPLE
# ========================================================

window = deque(maxlen=3)

for num in [10, 20, 30, 40, 50]:

    window.append(num)

    print("Current Window:", list(window))

# ========================================================
#           CHECK EMPTY
# ========================================================

test = deque()

if len(test) == 0:

    print("\nDeque is Empty")

else:

    print("\nDeque is Not Empty")

# ========================================================
#                   PROGRAM END
# ========================================================

# Important Methods:
#
# append()      -> Add at rear
# appendleft()  -> Add at front
# pop()         -> Remove from rear
# popleft()     -> Remove from front
# insert()      -> Insert at index
# remove()      -> Remove value
# rotate()      -> Rotate elements
# reverse()     -> Reverse deque
# clear()       -> Remove all elements
#
# Advantages:
#
# 1. Fast insertion at both ends
# 2. Fast deletion at both ends
# 3. Can be used as Stack
# 4. Can be used as Queue
# 5. Memory efficient
#
# ========================================================