"""
import time → Gives you access to functions for working 
with time, like time.sleep() and getting timestamps.

import pyautogui → Used for automation like taking screenshots, 
moving the mouse, typing, etc.

import tkinter as tk → Python’s built-in GUI toolkit, 
used here to create a simple app window.

"""
import time
import pyautogui
import tkinter as tk

def screenshot():  #Defines a function that takes a screenshot.
    name = int(round(time.time()*1000)) #returns the current time in seconds as a float
    name = 'D:/Screeshot App Python Project/screenshots data/{}.png'.format(name)

    #time.sleep()
    img = pyautogui.screenshot(name) #Takes a screenshot and directly saves it to name (file path)
    img.show() #Opens the image in your system’s default image viewer.

root = tk.Tk() #Creates the main Tkinter window (root is the application window).
frame = tk.Frame(root) #Creates a frame (container) inside the main window.
frame.pack()  #Places the frame into the window.

button = tk.Button(  #Creates a button widget inside the frame.
    frame,
    text='Take Screenshot',  #The label on the button. 
    command =screenshot) #When the button is clicked, it calls the screenshot() function.
button.pack(side = tk.LEFT)  #Places the button on the left side of the frame

close = tk.Button(
    frame,
    text="QUIT",
    command = quit)  #Clicking it will close the application.

close.pack(side=tk.LEFT)  #Places the "QUIT" button next to the "Take Screenshot" button.

root.mainloop() #Starts Tkinter’s event loop, which keeps the window open and listens for user interactions.

#screenshot()