from pynput import mouse
import win32gui
from pynput.keyboard import Controller, Key
import subprocess


keyboard = Controller()
def controller(x,y,button,isPressed):
    if not isPressed:
        return


    HWND = win32gui.GetForegroundWindow()
    window = win32gui.GetWindowText(HWND)
    windowName = window.lower()
    Class = win32gui.GetClassName(HWND)
    className = Class.lower()

    if button == mouse.Button.middle:

        if isPressed:
            keyboard.press(Key.ctrl)
            keyboard.press('.')

        else:
            keyboard.release('.')
            keyboard.release(Key.ctrl)

    if "progman" in className:
        if button == mouse.Button.x2:
            subprocess.Popen( r"C:\Users\chait\AppData\Local\Programs\Microsoft VS Code\bin\code.cmd",)

    else:

        if "visual studio" in windowName:
            # to run the code in vs code ----- press forward  button
            if button == mouse.Button.x2:
                keyboard.press(Key.ctrl)
                keyboard.press(Key.alt)
                keyboard.press('n')

                keyboard.release(Key.ctrl)
                keyboard.release(Key.alt)
                keyboard.release('n')

            
            # to stop therunning program in vs code ----- press backward button
            if button == mouse.Button.x1:
                keyboard.press(Key.ctrl)
                keyboard.press(Key.alt)
                keyboard.press('m')

                keyboard.release(Key.ctrl)
                keyboard.release(Key.alt)
                keyboard.release('m')   

        


listener = mouse.Listener(on_click=controller)
listener.start()
listener.join()