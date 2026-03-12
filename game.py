import random
from typing import Optional


def play_cli() -> None:
    secret_number = random.randint(1, 100)
    attempts = 0

    print("Я загадал число от 1 до 100. Попробуй угадать!")
    while True:
        raw = input("Введи число (или 'q' для выхода): ").strip()
        if raw.lower() in {"q", "й"}:
            print("Выход из игры. Загаданное число было:", secret_number)
            return
        if not raw.isdigit():
            print("Пожалуйста, вводи только целые числа или 'q' для выхода.")
            continue
        guess = int(raw)
        if not 1 <= guess <= 100:
            print("Число должно быть от 1 до 100.")
            continue

        attempts += 1
        if guess < secret_number:
            print("Загаданное число БОЛЬШЕ.")
        elif guess > secret_number:
            print("Загаданное число МЕНЬШЕ.")
        else:
            print(f"Поздравляю! Ты угадал число {secret_number} за {attempts} попыток.")
            return


def play_cli_loop() -> None:
    print("Добро пожаловать в игру 'Угадай число' (CLI)!")
    while True:
        play_cli()
        answer = input("Сыграть ещё раз? (y/n): ").strip().lower()
        if answer in {"y", "д", "да"}:
            continue
        if answer in {"n", "н", "no", "нет"}:
            print("Спасибо за игру! До встречи.")
            return


def _try_import_tkinter():
    try:
        import tkinter as tk  # type: ignore
        from tkinter import messagebox  # type: ignore

        return tk, messagebox
    except Exception:
        return None


class GuessNumberApp:
    def __init__(self, root, tk, messagebox) -> None:
        self.root = root
        self.tk = tk
        self.messagebox = messagebox
        self.root.title("Угадай число")
        self.root.minsize(420, 260)
        self.root.resizable(False, False)

        self.secret_number = 0
        self.attempts = 0

        self._build_ui()
        self.new_game()

    def _build_ui(self) -> None:
        self.root.configure(padx=18, pady=16)

        title = self.tk.Label(
            self.root,
            text="Игра «Угадай число»",
            font=("TkDefaultFont", 16, "bold"),
        )
        title.grid(row=0, column=0, columnspan=3, sticky="w")

        subtitle = self.tk.Label(
            self.root,
            text="Я загадал число от 1 до 100. Введи свой вариант ниже.",
            wraplength=380,
            justify="left",
        )
        subtitle.grid(row=1, column=0, columnspan=3, sticky="w", pady=(6, 12))

        self.tk.Label(self.root, text="Твое число:").grid(row=2, column=0, sticky="w")
        self.entry = self.tk.Entry(self.root, width=16)
        self.entry.grid(row=2, column=1, sticky="w")
        self.entry.bind("<Return>", lambda _evt: self.check_guess())

        self.check_button = self.tk.Button(self.root, text="Проверить", command=self.check_guess)
        self.check_button.grid(row=2, column=2, sticky="e")

        self.hint_var = self.tk.StringVar(value="")
        hint = self.tk.Label(
            self.root,
            textvariable=self.hint_var,
            font=("TkDefaultFont", 12),
            fg="#1f2937",
            wraplength=380,
            justify="left",
        )
        hint.grid(row=3, column=0, columnspan=3, sticky="w", pady=(14, 8))

        self.attempts_var = self.tk.StringVar(value="Попыток: 0")
        attempts = self.tk.Label(self.root, textvariable=self.attempts_var, fg="#374151")
        attempts.grid(row=4, column=0, columnspan=3, sticky="w", pady=(0, 12))

        self.new_game_button = self.tk.Button(self.root, text="Новая игра", command=self.new_game)
        self.new_game_button.grid(row=5, column=0, sticky="w")

        self.quit_button = self.tk.Button(self.root, text="Выход", command=self.confirm_quit)
        self.quit_button.grid(row=5, column=2, sticky="e")

        for col in range(3):
            self.root.grid_columnconfigure(col, weight=1)

    def new_game(self) -> None:
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.hint_var.set("Новая игра началась. Угадай число!")
        self.attempts_var.set("Попыток: 0")
        self.entry.delete(0, self.tk.END)
        self.entry.focus_set()

    def _parse_guess(self) -> Optional[int]:
        raw = self.entry.get().strip()
        if not raw:
            self.hint_var.set("Введите число от 1 до 100.")
            return None
        if not raw.isdigit():
            self.hint_var.set("Нужно ввести целое число (1–100).")
            return None
        guess = int(raw)
        if not 1 <= guess <= 100:
            self.hint_var.set("Число должно быть в диапазоне 1–100.")
            return None
        return guess

    def check_guess(self) -> None:
        guess = self._parse_guess()
        if guess is None:
            return

        self.attempts += 1
        self.attempts_var.set(f"Попыток: {self.attempts}")

        if guess < self.secret_number:
            self.hint_var.set("Загаданное число больше.")
        elif guess > self.secret_number:
            self.hint_var.set("Загаданное число меньше.")
        else:
            self.messagebox.showinfo(
                "Победа!",
                f"Ты угадал число {self.secret_number} за {self.attempts} попыток.",
            )
            self.new_game()

    def confirm_quit(self) -> None:
        if self.messagebox.askyesno("Выход", "Выйти из игры?"):
            self.root.destroy()


def main() -> None:
    imported = _try_import_tkinter()
    if imported is None:
        print(
            "GUI-версия недоступна: в этом Python нет поддержки tkinter (_tkinter).\n"
            "Запускаю консольную версию. Если нужен GUI, установите поддержку Tk "
            "и запустите снова."
        )
        play_cli_loop()
        return

    tk, messagebox = imported
    root = tk.Tk()
    GuessNumberApp(root, tk, messagebox)
    root.mainloop()


if __name__ == "__main__":
    main()

