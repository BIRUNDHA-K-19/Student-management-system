from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from gui_manager import MainScreen
from student_controller import StudentController

class SMSApp(App):
    def build(self):
        self.controller = StudentController()
        sm = ScreenManager()
        sm.add_widget(MainScreen(name="main", controller=self.controller))
        return sm

if __name__ == "__main__":
    SMSApp().run()
