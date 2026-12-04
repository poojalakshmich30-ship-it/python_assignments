# A custom iterator generates 0.0, 0.25, 0.5, 0.75 and 1.0.
class NumberIterator:
    def __init__(self, start=0.0, stop=1.0, step=0.25):
        self.current = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.stop:
            raise StopIteration
        value = self.current
        self.current += self.step
        return round(value, 2)

for number in NumberIterator():
    print(number)
