from modules import *
import os

setheadercolor("teal")
clear()
printtotal("lime")
firstcommand("green", "purple")
topcmds(12, "green","magenta")
mostargs("cd", 5, "yellow")
mostargs("tree", 5, "red")

if os.name == "posix":
    mostargs("python3", 12, "green")
    percentage("python3","green")
elif os.name == "nt":
    mostargs("python", 12, "green")
    percentage("python","green")

percentage("cd","blue")
top_pings(5, "green")
hourly("green", "purple")
byweekday("purple", "blue")
hourchart("green", "purple")
daychart("green", "yellow")
pacman_pkgs("blue")
aur_pkgs("paru", "purple")
reset()
