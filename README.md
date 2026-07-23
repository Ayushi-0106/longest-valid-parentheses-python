# Longest Valid Parentheses

## Problem Statement

Given a string containing only '(' and ')', find the length of the longest valid (well-formed) parentheses substring.

## Approach

This solution uses a stack to keep track of the indices of opening parentheses.

- The stack is initialized with `-1` as the starting index.
- When an opening parenthesis `(` is found, its index is pushed onto the stack.
- When a closing parenthesis `)` is found, the top element is removed.
- If the stack becomes empty, the current index is stored as the new starting point.
- Otherwise, the length of the current valid substring is calculated.
- The maximum valid length is updated whenever a longer valid substring is found.

## Algorithm

1. Create an empty stack and push `-1`.
2. Traverse the string from left to right.
3. If the current character is `(`, push its index.
4. Otherwise:
   - Pop the top element.
   - If the stack becomes empty, push the current index.
   - Otherwise, calculate the current valid substring length and update the answer if required.
5. Return the maximum length found.

## Time Complexity

**O(n)**

## Space Complexity

**O(n)**

## Sample Input

```text
)()())
```

## Sample Output

```text
4
```

## Language

Python 3
