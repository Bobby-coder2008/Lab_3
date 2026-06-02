class figure:
    def __init__(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c

    def volume(self):
        v = self.a*self.b*self.c
        print(f'объем = {v}')
        return v

    def info(self):
        print(f'высота = {self.a} длинна = {self.b} ширина = {self.c}')


class empty_figure(figure):
    def __init__(self, a, b, c, d):
        super().__init__(a, b, c)
        self.d = d

    def volume(self):
        figure1 = super().volume()
        figure2 = (self.a - self.d) * (self.b - self.d) * (self.c - self.d)
        volume1 = figure1-figure2
        print(f'Объем фигуры с полостью = {volume1}')

    def sides(self):
        print(f'Стороны фигуры с полостью: a={self.a}, b={self.b}, c={self.c}, d={self.d}')
        
