#!/bin/bash

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

HEIGHT=15
WIDTH=40
CHOICE_HEIGHT=4
BACKTITLE="Xmas tree header control trixie+"
TITLE="Xmas tree header control trixie+"
MENU="What would you like to do with the xmas-tree?"

OPTIONS=(1 "On"
         2 "Off"
         3 "RGB"
         4 "Randomsparkles"
         5 "onebyone"
         6 "huecycle"
         7 "choose a solid color"
         )

CHOICE=$(dialog --clear \
                --backtitle "$BACKTITLE" \
                --title "$TITLE" \
                --menu "$MENU" \
                $HEIGHT $WIDTH $CHOICE_HEIGHT \
                "${OPTIONS[@]}" \
                2>&1 >/dev/tty)

clear
case $CHOICE in
        1)
            python3 $SCRIPT_DIR/tree/on.py
            ;;
        2)  
            python3 $SCRIPT_DIR/tree/off.py
            ;;
        3) 
            python3 $SCRIPT_DIR/tree/examples/rgb.py
            ;;
        4) 
            python3 $SCRIPT_DIR/tree/examples/randomsparkles.py
            ;;
        5)
            python3 $SCRIPT_DIR/tree/examples/onebyone.py
            ;;
        6)
            python3 $SCRIPT_DIR/tree/examples/huecycle.py
            ;;
        7) 
            cd tree
            ./color-chooser.sh
            ;;
            
esac
