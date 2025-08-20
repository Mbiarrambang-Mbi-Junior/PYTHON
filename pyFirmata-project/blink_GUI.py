from tkinter import *
from tkinter import ttk
import pyfirmata

port = input("input/select your board port (W-COM,M-): ")

board_port = "COM" + port
board = pyfirmata.Arduino(board_port)

#create a tk window
root = Tk()
#window's tittle
root.title("Firmata Arduino controller")
#window size
root.resizable(600, 600)

#pin setup
led = board.get_pin('d:13:o')

#on function to turn on led
def ON():
    led.write(1)
#on function to turn off led
def OFF():
    led.write(0)
#create bottuns for the window
ttk.Button(root, text="LED ON", width="11", command=ON).grid(row=1, column=0, ipadx= 1, ipady= 1)
ttk.Button(root, text="LED OFF", width="11", command=OFF).grid(row=1, column=1, ipadx= 1, ipady= 1)


root.mainloop()
#print(board_port)