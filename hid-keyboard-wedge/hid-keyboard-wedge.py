
import board
import digitalio

import time

colpins = [
    board.GP14, board.GP15, board.GP16, board.GP17,
    board.GP18, board.GP19, board.GP20, board.GP21
]

rowpins = [
    board.GP0, board.GP1, board.GP2, board.GP3,
    board.GP4, board.GP5, board.GP6, board.GP7,
    board.GP8, board.GP9, board.GP10, board.GP11,
    board.GP12, board.GP13, board.GP22, board.GP26
]

cols = [ digitalio.DigitalInOut( pin ) for pin in colpins ]
rows = [ digitalio.DigitalInOut( pin ) for pin in rowpins ]

for col in cols:
    col.direction = digitalio.Direction.INPUT
    col.pull = digitalio.Pull.UP

for row in rows:
    row.direction = digitalio.Direction.OUTPUT
    row.value = 0

keys = [
    #      0          1         2         3         4        5        6       7
    [   "lalt",        "",     "a",        "",       "",      "",      "",  "ralt"  ], #  0  *** alt keys
    [     "f2",       "i",      "",    "left",      ",",     "k",    "f1",     "7"  ], #  1
    [    "del",       "6",    "up",    "bksp",      "m",     "u",      "",     "j"  ], #  2
    [    "esc",        "",    "fn",        "",       "",      "",      "",      ""  ], #  3
    [  "right",       "9",    "\\",        "",      "/",     "p",    "f3",     ";"  ], #  4
    [     "f4",       "8",      "",   "enter",      ".",     "o",  "down",     "l"  ], #  5
    [      "n",       "0",     "y",       "5",      "'",     "-",     "h",     "["  ], #  6
    [      "b",       "=",     "4",       "t",       "",     "]",     "g",      ""  ], #  7
    [      "v",        "",     "3",       "e",       "",      "",     "f",      ""  ], #  8
    [     "f5",      "f6",     "2",       "r",       "",    "f7",     "c",    "f8"  ], #  9
    [       "",  "rshift",      "",  "lshift",       "",      "",      "",      ""  ], # 10  *** shift keys
    [       "",        "",     "s",        "",      "`",      "",   "win",      ""  ], # 11  *** win key
    [      "z",        "",      "",       "q",      "d",  "caps",      "",   "tab"  ], # 12
    [       "",        "",  "menu",        "",  "space",      "",      "",      ""  ], # 13  *** menu key
    [       "",        "",      "",    "ctrl",       "",      "",      "",      ""  ], # 14  *** ctrl key
    [      "x",     "f10",     "1",       "w",   "pgdn",   "f11",    "f9",   "f12"  ]  # 15
]

lastkey = ""
lastms = 0
while True:
    keyr = -1
    keyc = -1
    pressed = False
    for r, row in enumerate( rows ):
        row.value = 0
        s = ""
        for c, col in enumerate( cols ):
            val = int( col.value )
            if val == 0:
                pressed = True
                keyr = r
                keyc = c
            sval = str( val )
            s = s + sval + " "
        row.value = 1
    if pressed:
        key = keys[ keyr ][ keyc ]
        if key != lastkey:
            lastkey = key
            now = time.monotonic()
            print( str( keyr ) + " : " + str( keyc ) + " : " + key + " : " + s )
    else:
        #print( lastkey )
        lastkey = ""
    #time.sleep( 0.10 )

