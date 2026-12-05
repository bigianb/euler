
input = "[1->9] [*6] [6] [*9] [oct] [3] [bksp] [0->9] [/2]".split()

example = "[9] [*9] [/2] [1->9] [oct] [bksp]".split()

import sys
sys.setrecursionlimit(10000)

def press_button(cur_display, button):
    button = button[1:-1]
    str_display = str(cur_display)
    if button == "oct":
        return int(oct(cur_display)[2:])
    elif button == "bksp":
        if len(str_display) <= 1:
            return 0
        else:
            return int(str_display[:-1])
    elif len(button) == 1:
        str_display += button
        return int(str_display)
    elif button[0] == '*':
        return cur_display * int(button[1])
    elif button[0] == '/':
        return cur_display // int(button[1])
    else:
        return int(str_display.replace(button[0], button[3]))
    

def press_buttons(cur_display, buttons, numbers_seen, presses_left):
    if presses_left > 0:
        for button in buttons:
            new_display = press_button(cur_display, button)
            press_buttons(new_display, buttons, numbers_seen, presses_left - 1)
    numbers_seen.add(cur_display)

numbers = set()
press_buttons(0, example, numbers, 3)

print("Example - should be 4268: ")
print(sum(numbers))

print("\nPart 1")
numbers = set([0])
press_buttons(0, input, numbers, 3)
print(sum(numbers))

def press_buttons_2(cur_display, buttons, numbers_seen):
    # For this display value, press every button and make a list of the new numbers
    child_numbers = set()
    for button in buttons:
        new_display = press_button(cur_display, button)
        if new_display < 10000:
            child_numbers.add(new_display)

    # for each new number, if we have not seen it before, press every button
    for new_number in child_numbers:
        if new_number not in numbers_seen:
            numbers_seen.add(new_number)
            press_buttons_2(new_number, buttons, numbers_seen)
        
    

numbers = set()
press_buttons_2(0, example, numbers)

print("Example - should be 35332647: ")
print(sum(numbers))

numbers = set()
press_buttons_2(0, input, numbers)

print(sum(numbers))