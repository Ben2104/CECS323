class Option:
    def __init__(self, prompt: str, action: str):
        self.prompt = prompt
        self.action = action


    def get_prompt(self) -> str:       # -> str: return type for function
        return self.prompt
    def get_action(self) -> str:
        return self.action
    
    def __str__(self) -> str:
        return "Prompt {prompt}, Action {action}".format(
            prompt=self.prompt, action=self.action
        ) # .format(): insert values into string
          # __str__(): same as toString() in Java
    """Represents a selectable menu option.

    Each Option has a `prompt` (what the user sees) and an `action`
    (a string that `main.py` will eval or use to route behavior).
    """