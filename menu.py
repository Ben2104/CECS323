from option import Option

class Menu:
    """
    A Menu holds a list of `Option` objects and a prompt.

    The project's existing `main.py` accesses `menu.prompt` and
    `menu.options` directly (that's still supported). This class adds a
    `menu_prompt()` helper that mirrors the sample project's behavior.
    """
    def __init__(self, name: str, prompt: str, options: list[Option]):
        self.name = name
        self.prompt = prompt
        self.options = options

    def menu_prompt(self) -> str:
        """
        Display the available options and prompt the user to select one.

        Returns the action string of the selected Option.
        """
        results: bool = False
        final: int = -1
        n_options: int = len(self.options)
        while not results:
            print(self.prompt)
            index: int = 0
            for option in self.options:
                index += 1
                print("%3d - %s" % (index, option.get_prompt()))
            try:
                final = int(input('--> '))
                if final < 1 or final > n_options:
                    print("Choice is out of range, try again.")
                    results = False
                else:
                    results = True
            except ValueError:
                print("Not a valid integer, try again.")
        return self.options[final - 1].get_action()

    def last_action(self):
        """Return the action text for the last option (conventionally the exit)."""
        return self.options[len(self.options) - 1].get_action()