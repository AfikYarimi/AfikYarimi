"""
Q-Learning Agent - Snake.
Author: Afik Yarimi
Description: Training & Playing Snake using Q-Learning Agents, based on epsilon-greedy policy and Temporal Difference learning algorithm.
"""
from environment import Direction, SnakeGame
import random
from collections import defaultdict
import numpy as np

class QLearningPlay:
    """
    Q-Learning Agent - Snake, epsilon-greedy based.
    """
    def __init__(self):
        self.q = defaultdict(lambda: {a: 0.0 for a in self._actions()})
        self.lr = 0.1
        self.gamma = 0.9
        self.epsilon = 1.0
        self.epsilon_min = 0.01
        self.epsilon_decay = 0.995

    def _actions(self):
        """
        Returns list with all possible actions.
        """
        return [Direction.UP, Direction.DOWN, Direction.LEFT, Direction.RIGHT]

    def act(self, state):
        """
        Epsilon greedy action
        """
        if random.random() < self.epsilon:
            return random.choice(self._actions())
        return max(self.q[state].keys(), key=lambda k: self.q[state][k])

    def update(self, state, action, reward, next_state, done):
        """
        Update current state based on the best next state based on Bellman Optimality Equation.
        """
        best_next = max(self.q[next_state].values())
        target = reward
        if not done:
            target += self.gamma * best_next
        self.q[state][action] += self.lr * (target - self.q[state][action])

    def decay_epsilon(self):
        """
        Decay epsilon by epsilon_decay.
        """
        self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)

def get_state(game):
    """
    Returns the state of the snake, the direction it moves to, and where the food relative to the snake.
    """
    head = game.head
    food = game.food
    food_dir_x = 0
    if food.x > head.x:
        food_dir_x = 1
    elif food.x < head.x:
        food_dir_x = -1
    food_dir_y = 0
    if food.y > head.y:
        food_dir_y = 1
    elif food.y < head.y:
        food_dir_y = -1
    return (head.x, head.y, food_dir_x, food_dir_y, game.direction)

def train(episodes=2000):
    """
    Train Q-Learning Agent to play Snake.
    """
    agent = QLearningPlay()
    for episode in range(episodes):
        game = SnakeGame(dim=(6, 6), speed=0)
        state = get_state(game)
        done = False
        while not done:
            action = agent.act(state)
            status, done, score = game.play_step(action)
            next_state = get_state(game)
            reward = -0.1
            if status == game.Status.EAT:
                reward = 10
            elif status in (game.Status.COLLISION, game.Status.TIME_OUT):
                reward = -10
            agent.update(state, action, reward, next_state, done)
            state = next_state
        agent.decay_epsilon()
        if episode % 100 == 0:
            print(f"Episode {episode}, epsilon={agent.epsilon:.3f}")
    return agent

def play_game(agent):
    """
    Gets agent and play Snake.
    """
    game = SnakeGame(dim=(6, 6), speed=10)
    state = get_state(game)
    done = False
    while not done:
        action = agent.act(state)
        status, done, score = game.play_step(action)
        state = get_state(game)
    return score

def main():
    """
    Gets trained Q-Learning Agent and plays Snake - N times.
    """
    agent = train()
    games_to_play = 50
    scores = []
    for _ in range(games_to_play):
        scores.append(play_game(agent))
    scores = np.array(scores)
    print(f"Mean score: {np.mean(scores):.2f}")
    print(f"STD score: {np.std(scores):.2f}")

if __name__ == "__main__":
    main()
