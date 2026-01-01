HISTORY_FILE = "history.txt"

def show_history():
    try:
        file = open(HISTORY_FILE, 'r')
        lines = file.readlines()
        file.close()

        if len(lines) == 0:
            print("No history to show!")
        else:
            for line in reversed(lines):
                print(line.strip())

    except FileNotFoundError:
        print("No history found yet.")


def clear_history():
    file = open(HISTORY_FILE, 'w')
    file.close()
    print("History has been cleared")

def save_to_history(equation, result):
    file = open(HISTORY_FILE, 'a')
    file.write(equation + "=" + str(result) + "\n")
    file.close()

def calculate(user_input):
    part = user_input.split()
    if len(part) != 3:
        print("invalid input. Use Format: number operator (e.g 8 + 8)")
        return
    num1 = float(part[0])
    operator = part[1]
    num2 = float(part[2])

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            print('You cannot divide by zero, choose different number')
        result = num1/num2
    else:
        print("Invalid operator. Only only +, -, *, / ")

    if int(result) == result:
        result = int(result)
    print("Result : ",  result)

def main():
    print("------SIMPLE CALCULATOR------ " "\n" "Choose the option below :\n HISTORY\n CLEAR\n EXIT: ")
    while True:
        user_input = input("Enter calculation ( + - * / ) or command (HISTORY CLEAR EXIT) : " )
        if user_input == 'EXIT':
            print('Goodbye')
            break
        elif user_input == "HISTORY":
            show_history()
        elif user_input == "CLEAR":
            clear_history()
        else:
            calculate(user_input)

main()
