from Fitness.AbstractFitness import AbstractFitness
from Fitness.libs.TicTacToe import TicTacToe

class TicTacToeProblem(AbstractFitness):
    def __init__(self):
        super().__init__()
        self.task = TicTacToe(difficulty=0)
        self.gamma = 0.95

    def settings(self):
        return {"optimization_goal": "max"}

    def inputs(self):
        return {
            "x0": "int", "x1": "int", "x2": "int",
            "x3": "int", "x4": "int", "x5": "int",
            "x6": "int", "x7": "int", "x8": "int"
        }

    def outputs(self):
        return list(range(9))

    def evaluate(self, individual):
        total_fitness = 0
        num_games = 10

        for _ in range(num_games):
            obs, done, _ = self.task.reset()
            discounted_return = 0.0
            step = 0

            while not done:
                out = individual.evaluate(obs)
                action = int(abs(round(out))) % 9 if out is not None else 0
                obs, done, r = self.task.step(action)

                discounted_return += (self.gamma ** step) * r
                step += 1

            total_fitness += discounted_return

        return total_fitness / num_games
