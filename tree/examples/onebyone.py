from gpiozero import SPIDevice
from time import sleep

class Pixel:
    def __init__(self, parent, index):
        self.parent = parent
        self.index = index

    @property
    def value(self):
        return self.parent.value[self.index]

    @value.setter
    def value(self, value):
        new = list(self.parent.value)
        new[self.index] = value  # fixed
        self.parent.value = tuple(new)

class RGBXmasTree(SPIDevice):
    def __init__(self, pixels=25, brightness=0.5, mosi_pin=12, clock_pin=25):
        super().__init__(mosi_pin=mosi_pin, clock_pin=clock_pin)
        self._pixels = [Pixel(self, i) for i in range(pixels)]
        self._value = [(0,0,0)]*pixels
        self.brightness = brightness
        self.off()

    def __len__(self):
        return len(self._pixels)

    def __getitem__(self, i):
        return self._pixels[i]

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, vals):
        start = [0]*4
        end = [0]*5
        b = 0b11100000 | int(self.brightness*31)
        data = start
        for r,g,b_ in vals:
            data += [b, int(b_*255), int(g*255), int(r*255)]
        data += end
        self._spi.transfer(data)
        self._value = vals

    def set_pixel(self, i,r,g,b):
        self._pixels[i].value = (r,g,b)

    def off(self):
        self.value = [(0,0,0)]*len(self)

if __name__ == '__main__':
    tree = RGBXmasTree()
    try:
        while True:
            tree.off()
            for i in range(len(tree)):
                tree.set_pixel(i, 1, 0, 0)  # red one by one
                sleep(0.1)
            sleep(0.5)
            for i in range(len(tree)):
                tree.set_pixel(i, 0, 1, 0)  # green one by one
                sleep(0.1)
            sleep(0.5)
            for i in range(len(tree)):
                tree.set_pixel(i, 0, 0, 1)  # blue one by one
                sleep(0.1)
            sleep(0.5)
    except KeyboardInterrupt:
        tree.off()
