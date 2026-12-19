#!/bin/bash

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

HEIGHT=15
WIDTH=40
CHOICE_HEIGHT=4
BACKTITLE="color chooser rpi xmas tree"
TITLE="color chooser rpi xmas tree"
MENU="What color would you like to choose?"

OPTIONS=(1 "red"
         2 "green"
         3 "blue"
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
            python3 $SCRIPT_DIR/s-colors/red.py
            ;;
        2)  
            python3 $SCRIPT_DIR/s-colors/green.py
            ;;
        3) 
            python3 $SCRIPT_DIR/s-colors/blue.py
            ;;
            
esac
