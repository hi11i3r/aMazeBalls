from tkinter import * # type: ignore
from tkinter import ttk

import random

TITLE: str = "aMazeBalls"
BG_COL: str = "gray11"
LN_COL: str = "cornflower blue"


class Window:

    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.root = Tk()
        self.root.wm_title(TITLE)
        self.Canv = Canvas(self.root, width = self.width, height = self.height, bg=BG_COL)
        self.Canv.pack()
        self.isRunning: bool = False 
        self.root.protocol("WM_DELETE_WINDOW", self.close)

    def redraw(self) -> None:
        self.root.update_idletasks()
        self.root.update()

    def wait_for_close(self) -> None:
        self.isRunning = True
        while self.isRunning == True:
            self.redraw()

    def close(self):
        print("Setting run variable ...")
        self.isRunning = False

class Point:

    def __init__(self, xc: int, yc: int):
        self.x = xc
        self.y = yc      

class Line:

    def __init__(self, frm: Point, too: Point):
        self.start = frm
        self.end = too

    def draw(self, canvas: Canvas, col: str):
        canvas.create_line(self.start.x, self.start.y, self.end.x, self.end.y, fill=col, width=8)

LN_COL
def main(*args):
    win = Window(800, 600)
    pntList: list[Point] = []
    for i in range(0, 23):
        pntList.append(Point(random.randint(1, 800), random.randint(1, 600)))
        #print(f"{poi.x} {poi.y}")
    for j in range(0, len(pntList) - 2):
        line  = Line(pntList[j], pntList[j + 1])
        line.draw(win.Canv, LN_COL)
    win.wait_for_close()

"""
    try:
        value = float(feet.get())
        meters.set(round(0.3048 * value, 4))
    except ValueError:
        pass
root = Tk()
root.title("Feet to Meters")

mainframe = ttk.Frame(root, padding=(3, 3, 12, 12))
mainframe.grid(column=0, row=0, sticky=(N, W, E, S))

feet = StringVar()
feet_entry = ttk.Entry(mainframe, width=7, textvariable=feet)
feet_entry.grid(column=2, row=1, sticky=(W, E))

meters = StringVar()
ttk.Label(mainframe, textvariable=meters).grid(column=2, row=2, sticky=(W, E))

ttk.Button(mainframe, text="Calculate", command=main).grid(column=3, row=3, sticky=W)

ttk.Label(mainframe, text="feet").grid(column=3, row=1, sticky=W)
ttk.Label(mainframe, text="is equivalent to").grid(column=1, row=2, sticky=E)
ttk.Label(mainframe, text="meters").grid(column=3, row=2, sticky=W)

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
mainframe.columnconfigure(2, weight=1)
for child in mainframe.winfo_children(): 
    child.grid_configure(padx=5, pady=5)

feet_entry.focus()
root.bind("<Return>", main)

root.mainloop()

"""

if __name__ == "__main__":
    main()