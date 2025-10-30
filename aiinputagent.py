from logger import log_event

class AIInputAgent:
    def __init__(self):
        log_event("🤖 AI Input Agent ready to configure zip cracking.")

    def ask_yes_no(self, prompt):
        while True:
            try:
                response = input(f"{prompt} (y/n): ").strip().lower()
            except EOFError:
                return False
            if response in ('y', 'n'):
                return response == 'y'
            print("Please enter 'y' or 'n'.")

    def ask_int(self, prompt, default):
        try:
            raw = input(f"{prompt} (default={default}): ").strip()
        except EOFError:
            return int(default)
        try:
            return int(raw) if raw != '' else int(default)
        except ValueError:
            print("Invalid input. Using default.")
            return int(default)

    def collect_settings(self):
        print("🔐 Configure ZIP password cracking settings (press Enter to accept defaults):")
        try:
            zippath = input("Enter ZIP file name (e.g., secret.zip) [leave blank to skip]: ").strip()
        except EOFError:
            zippath = ""
        minlen = self.ask_int("Minimum password length", 4)
        maxlen = self.ask_int("Maximum password length", 6)
        useupper = self.ask_yes_no("Include uppercase letters?")
        uselower = self.ask_yes_no("Include lowercase letters?")
        usedigits = self.ask_yes_no("Include digits?")
        usesymbols = self.ask_yes_no("Include symbols?")

        settings = {
            'zippath': zippath or "",
            'minlen': minlen,
            'maxlen': maxlen,
            'useupper': useupper,
            'uselower': uselower,
            'usedigits': usedigits,
            'usesymbols': usesymbols
        }

        log_event(f"🧠 Settings collected: {settings}")
        return settings
