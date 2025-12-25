from textual.app import App, ComposeResult
from textual.widgets import Header, Footer


# toogle mode syntax not working, maybe obsolete
class StopwatchApp(App):
    
#    BINDINGS = [("d", "toogle_dark", "Toogle dark mode")]

    def compose(self) -> ComposeResult:
        yield Header()
        yield Footer()

#    def action_toogle_dark(self) -> None:
#        self.dark = not self.dark



if __name__ == '__main__':
    app = StopwatchApp()
    app.run()
