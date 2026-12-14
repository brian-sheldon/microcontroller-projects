# Dev of a replacement controller for the Microsoft Wedge Bluetooth Keyboard

The goal it to create a programmable compact full size keyboard with a varity of interfaces.  As I have had and used the Microsoft Wedge Bluetooth Keyboard for quite some time, I am used to the compact key spacing.  However, I now want to reuse this computer for other projects that may require a USB connection or for even less powerful systems, a serial connection to avoid having to add USB host functionality.  I may use this in some future cyberdeck or maybe even as a portable computer to use with tiny pocket computers like the M5Cardputer, which is why a serial or I2C connection would be a more suitable interface.

# Current Status

Dec. 13, 2026:

- Received a breakout board that matches the ribbon cable coming from the key matrix part of the keyboard.  The ffc connector is a 28 pin 1.0 mm spacing connector.
- Before removing the keyboards original control board, measured the voltage on each pin of the connector to help narrow down the pins used for columns and rows.
- Connected the breakout and painstakingly worked out the key matrix of the keyboard.  It is organized as 16 scan rows with 8 columns.  Typical of energy efficient bluetooth keyboards, the gpios connected to the 8 column pins each use a pull up resistor.  When the microcontroller is asleep, all the gpios connected to the row pins are set to a value of 0.  This results in all keyboard rows appearing active simultaneously, which ensures that any key pressed on the keyboard will cause the appropriate column pin to go low.  The 8 column pins are configured to wakeup the microcontroller if any of them go low.  Once the microcontroller wakes up, it sets all the rows to high, then scans each row to identify what specific key or keys were pressed.  One of the main reasons I choose this keyboard is that it is able to wake up and instantly capture key presses including the one that woke it up.  My first attempt at buying a compact bluetooth keyboard, led me to realize that some keyboards will not wake up quick enough, so if you are programming, stop and think, then start typing, you may lose some of the keys you typed before the keyboard is active.  I then tested every keyboard I was considering before even leaving the store.  After testing about half a dozen keyboards, the Microsoft Wedge Keyboard was the only one that didn't lose key presses before waking up.  I am sure most newer keyboards have probably resolved this issue, but I haven't actually tested any in recent years.
- Note: One issue I had not realized was that this keyboard does not lshave anti-ghosting diodes.  Most of the time, this is not an issue, but I would prefer to put work into a keyboard with all the features I would want.  But for now, I will continue.
- Following is the key matrix for the keyboard

```
keys = [
    #      0          1         2         3         4        5        6       7
    [   "lalt",        "",     "a",        "",       "",      "",      "",  "ralt"  ], #  0
    [     "f2",       "i",      "",    "left",      ",",     "k",    "f1",     "7"  ], #  1
    [    "del",       "6",    "up",    "bksp",      "m",     "u",      "",     "j"  ], #  2
    [    "esc",        "",    "fn",        "",       "",      "",      "",      ""  ], #  3
    [  "right",       "9",    "\\",        "",      "/",     "p",    "f3",     ";"  ], #  4
    [     "f4",       "8",      "",   "enter",      ".",     "o",  "down",     "l"  ], #  5
    [      "n",       "0",     "y",       "5",      "'",     "-",     "h",     "["  ], #  6
    [      "b",       "=",     "4",       "t",       "",     "]",     "g",      ""  ], #  7
    [      "v",        "",     "3",       "e",       "",      "",     "f",      ""  ], #  8
    [     "f5",      "f6",     "2",       "r",       "",    "f7",     "c",    "f8"  ], #  9
    [       "",  "rshift",      "",  "lshift",       "",      "",      "",      ""  ], # 10
    [       "",        "",     "s",        "",      "`",      "",   "win",      ""  ], # 11
    [      "z",        "",      "",       "q",      "d",  "caps",      "",   "tab"  ], # 12
    [       "",        "",  "menu",        "",  "space",      "",      "",      ""  ], # 13
    [       "",        "",      "",    "ctrl",       "",      "",      "",      ""  ], # 14
    [      "x",     "f10",     "1",       "w",   "pgdn",   "f11",    "f9",   "f12"  ]  # 15
]
```


