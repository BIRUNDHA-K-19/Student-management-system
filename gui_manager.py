from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen

class MainScreen(Screen):
    def __init__(self, controller, **kw):
        super().__init__(**kw); self.c = controller
        lay = BoxLayout(orientation="vertical", padding=8, spacing=5)

        form = GridLayout(cols=2, spacing=5, size_hint_y=0.45)
        self.n = TextInput(hint_text="Name"); self.r = TextInput(hint_text="Roll No.")
        self.d = TextInput(hint_text="Department"); self.g = TextInput(hint_text="CGPA")

        for lbl, inp in [("Name", self.n), ("Roll No", self.r),
                         ("Dept", self.d), ("CGPA", self.g)]:
            form.add_widget(Label(text=lbl)); form.add_widget(inp)

        btns1 = GridLayout(cols=3, spacing=5, size_hint_y=0.22)
        for t, f in [("Add", self.add), ("Search", self.search), ("Delete", self.delete)]:
            btns1.add_widget(Button(text=t, on_press=f))

        btns2 = GridLayout(cols=2, spacing=5, size_hint_y=0.22)
        for t, f in [("Update", self.update), ("View All", self.view_all)]:
            btns2.add_widget(Button(text=t, on_press=f))

        self.out = TextInput(readonly=True)
        for w in (form, btns1, btns2, self.out): lay.add_widget(w)
        self.add_widget(lay)

    def add(self, *a):
        self.out.text = self.c.add_student(self.n.text, self.r.text, self.d.text, self.g.text)

    def search(self, *a):
        roll = self.r.text.strip()
        self.out.text = "Enter Roll Number" if not roll else self.c.search_student(roll)

    def update(self, *a):
        self.out.text = self.c.update_student(self.r.text, self.n.text, self.d.text, self.g.text)

    def delete(self, *a):
        self.out.text = self.c.delete_student(self.r.text)

    def view_all(self, *a):
        self.out.text = self.c.view_all()
