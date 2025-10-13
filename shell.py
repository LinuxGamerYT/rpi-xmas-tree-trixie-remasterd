from os import system as sys

pyses = sys("pidof python3")
pykill = sys("kill -9 {pyses}")

while True:
        cli = input("root# ")

        if cli == "on":
                sys("python3 /home/pi/rgbxmastree/on.py")
        if cli == "off":
                sys("python3 /home/pi/rgbxmastree/off.py")
        if cli == "rgb":
                sys("python3 /home/pi/rgbxmastree/examples/rgb.py")
        if cli == "huecycle":
                sys("python3 /home/pi/rgbxmastree/examples/huecycle.py")
        if cli == "onebyone":
                sys("python3 /home/pi/rgbxmastree/examples/onebyone.py")
        if cli == "randomsparkles":
                sys("python3 /home/pi/rgbxmastree/examples/randomsparkles.py")
        if cli == "help":
                print("""
                        here are all possible commands:
                        off - this will turn off the xmas tree
                        on - this will turn on the xmas tree
                        rgb - this will turn on rgb mode
                        huecycle - this will turn on huecycle mode
                        onebyone - this will turn on onebyone mode
                        randomsparkles - this will turn on randomsparkles mode
                        exit - exit this shell
                """)
        if cli == "exit":
                sys(pykill)
