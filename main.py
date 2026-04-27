from kivymd.app import MDApp
from kivy.lang.builder import Builder
from kivy.core.window import Window
from kivy.graphics import Line, Color, Rectangle
from kivy.uix.widget import Widget
from math import cos, sin, pi
from kivymd.uix.slider import MDSlider

class DrawingWidget(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.current_color = (0, 0, 0, 1)
        self.current_mode = 'pen'
        self.current_size = 5
        self.drawing = False
        with self.canvas.before:
            Color(1, 1, 1, 1)
            Rectangle(pos=self.pos, size=self.size)
    def on_size(self, *args):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(1, 1, 1, 1)
            Rectangle(pos=self.pos, size=self.size)
    def on_touch_down(self, touch):
        if not self.collide_point(*touch.pos):
            return False
        if self.current_mode == 'pen':
            self.drawing = True
            with self.canvas:
                Color(*self.current_color)
                Line(points=[touch.x, touch.y], width=self.current_size)
            touch.ud['line'] = self.canvas.children[-1]
            return True
        elif self.current_mode == 'hexagon':
            self.draw_hexagon(touch.x, touch.y)
            return True
        elif self.current_mode == 'eraser':
            self.drawing = True
            with self.canvas:
                Color(1, 1, 1, 1)
                Line(points=[touch.x, touch.y], width=20)
            touch.ud['line'] = self.canvas.children[-1]
            return True
        return super().on_touch_down(touch)

    def on_touch_move(self, touch):
        if self.drawing:
            if not self.collide_point(*touch.pos):
                self.drawing = False
                return True
            line = touch.ud.get('line')
            if line:
                line.points += [touch.x, touch.y]
            return True
        return super().on_touch_move(touch)

    def on_touch_up(self, touch):
        self.drawing = False
        return super().on_touch_up(touch)

    def draw_hexagon(self, x, y):
        radius = 50
        points = []
        for i in range(7):
            angle = i * (2 * pi / 6) - pi / 2
            px = x + radius * cos(angle)
            py = y + radius * sin(angle)
            points.extend([px, py])
        with self.canvas:
            Color(*self.current_color)
            Line(points=points, width=self.current_size)

    def clear(self):
        self.canvas.clear()
        with self.canvas.before:
            Color(1, 1, 1, 1)
            Rectangle(pos=self.pos, size=self.size)

    def set_mode(self, mode):
        self.current_mode = mode

    def set_color(self, r, g, b):
        self.current_color = (r, g, b, 1)

class DrawApp(MDApp):
    def build(self):
        self.title = 'Рисовалка'
        self.theme_cls.theme_style = 'Light'
        self.theme_cls.primary_palette = 'Blue'
        return Builder.load_file('ui.kv')

    def clear_canvas(self):
        self.root.ids.drawing_widget.clear()

    def set_mode_pen(self):
        self.root.ids.drawing_widget.set_mode('pen')

    def set_mode_hexagon(self):
        self.root.ids.drawing_widget.set_mode('hexagon')

    def set_mode_eraser(self):
        self.root.ids.drawing_widget.set_mode('eraser')

    def update_color(self, *args):
        r = self.root.ids.slider_r.value / 255.0
        g = self.root.ids.slider_g.value / 255.0
        b = self.root.ids.slider_b.value / 255.0
        self.root.ids.drawing_widget.set_color(r, g, b)
        self.root.ids.label_r.text = f'Красный: {int(self.root.ids.slider_r.value)}'
        self.root.ids.label_g.text = f'Зелёный: {int(self.root.ids.slider_g.value)}'
        self.root.ids.label_b.text = f'Синий: {int(self.root.ids.slider_b.value)}'

    def go_to_draw(self):
        self.root.current = 'draw'

    def go_to_settings(self):
        self.root.current = 'settings'

if __name__ == '__main__':
    DrawApp().run()