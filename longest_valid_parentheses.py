def longest_valid_parentheses(s):

    stack = []
    stack.append(-1)

    longest_length = 0
    index = 0

    while index < len(s):

        if s[index] == '(':
            stack.append(index)

        else:

            if len(stack) > 0:
                stack.pop()

            if len(stack) == 0:
                stack.append(index)

            else:
                current_length = index - stack[-1]

                if current_length > longest_length:
                    longest_length = current_length

        index = index + 1

    return longest_length


def main():

    user_input = input("Enter the string: ")

    answer = longest_valid_parentheses(user_input)

    print("Length of longest valid parentheses substring:", answer)


if __name__ == "__main__":
    main()