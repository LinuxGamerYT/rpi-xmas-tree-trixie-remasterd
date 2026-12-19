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
        new_parent_value = list(self.parent.value)
        new_parent_value[self.index] = value
        self.parent.value = tuple(new_parent_value)

    def on(self):
        self.value = (1, 1, 1)

    def off(self):
        self.value = (0, 0, 0)


class RGBXmasTree(SPIDevice):
    def __init__(self, pixels=25, brightness=0.1, mosi_pin=12, clock_pin=25, *args, **kwargs):
        super().__init__(mosi_pin=mosi_pin, clock_pin=clock_pin, *args, **kwargs)
        self._pixels = [Pixel(parent=self, index=i) for i in range(pixels)]
        self._value = [(0, 0, 0)] * pixels
        self.brightness = brightness
        self.off()

    def __len__(self):
        return len(self._pixels)

    def __getitem__(self, index):
        return self._pixels[index]

    def __iter__(self):
        return iter(self._pixels)

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, values):
        start_of_frame = [0] * 4
        end_of_frame = [0] * 5
        brightness_byte = 0b11100000 | int(self.brightness * 31)

        # Convert RGB tuples to APA102 data
        pixel_data = []
        for r, g, b in values:
            pixel_data.extend([brightness_byte, b, g, r])

        data = start_of_frame + pixel_data + end_of_frame
        self._spi.transfer(data)
        self._value = values

    def set_pixel(self, index, r, g, b):
        self._pixels[index].value = (r, g, b)

    def on(self):
        self.value = [(1, 1, 1)] * len(self)

    def off(self):
        self.value = [(0, 0, 0)] * len(self)

    def close(self):
        super().close()


if __name__ == '__main__':
    tree = RGBXmasTree(pixels=25, brightness=1)

    # Example: Set all pixels to red
    tree.value = [(1, 0, 0)] * len(tree)
    sleep(2)

    # Example: Set all pixels to blue
    tree.value = [(0, 1, 0)] * len(tree)
    sleep(2)

    # Example: Set all pixels to green
    tree.value = [(0, 0, 1)] * len(tree)
    sleep(2)
    # Example: Turn all pixels off
    tree.off()
    tree.close()
