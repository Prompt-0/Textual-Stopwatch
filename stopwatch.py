from textual.app import App, ComposeResult
from textual.containers import HorizontalGroup, VerticalScroll
from textual.widgets import Footer, Header, Button, Digits

class TimeDisplay(Digits):
    """A widget to display elapsed time"""

class Stopwatch(HorizontalGroup):
    """A stopwatch widget"""

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Even handler called when a button is pressed"""
        if event.button.id == "start":
            self.add_class("started")
        elif event.button.id == "stop":
            self.remove_class("started")

    def compose(self) -> ComposeResult:
        yield Button("Start", id="start", variant="success")
        yield Button("Stop", id="stop", variant="error")
        yield Button("Reset", id="reset")
        yield TimeDisplay("00:00:00:00")

class StopwatchApp(App):
    """A Textual app to mangage stopwatches"""

    CSS_PATH = "stopwatch.tcss"
    BINDINGS = [("d", "toggle_dark", "Toggle dark mode")]

    def compose(self) -> ComposeResult:
        """Child Widgets for the App"""
        yield Header()
        yield Footer()
        yield VerticalScroll(Stopwatch(), Stopwatch(), Stopwatch())

    def action_toggle_dark(self) -> None:
        """An action to toggle dark theme"""
        self.theme = ("textual-dark" if self.theme == "textual-light" else "textual-light")


if __name__ == "__main__":
    app = StopwatchApp()
    app.run()