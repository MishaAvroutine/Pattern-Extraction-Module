from tkinter import *
import re
import sys
import os


WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600


class TkWindowExtractor:
    def __init__(self):
        self._tk_class = Tk()
        self._tk_class.title("PEM")



    def run(self):
        self._tk_class.mainloop()



def main():
    pass

if __name__ == "__main__":
    main()