from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Courier", 24, "normal")
DATA_FILE = "data.txt"


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.hideturtle()
        self.penup()
        self.color("white")
        self.goto(0, 270)

        # Load high score safely
        try:
            with open(DATA_FILE, "r") as file:
                data = file.read().strip()
                if data.isnumeric():
                    self.high_score = int(data)
                else:
                    self.high_score = 0
        except FileNotFoundError:
            self.high_score = 0

        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score}  High Score: {self.high_score}", align=ALIGNMENT, font=FONT)

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open(DATA_FILE, "w") as file:
                file.write(str(self.high_score))

        self.score = 0
        self.update_scoreboard()

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()

    def game_over(self):
        self.reset()
        self.goto(0, 0)
        self.write("GAME OVER", align=ALIGNMENT, font=("Courier", 30, "bold"))