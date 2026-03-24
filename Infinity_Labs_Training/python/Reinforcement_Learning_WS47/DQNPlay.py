"""
DQN Agent - Playing Snake.
Author: Afik Yarimi
Description: Deep Q-Learning is used in a Reinforcement Learning process to create agent that will play Snake.
DQN was used to approximate the next best state-action pair which in turn was used to calculate the target state-pair value combined with the current reward.
DQN was also used to predict the current state-action pair and to optimize itself with the target.
DQN was optimized by Adam Optimizer using MSE loss function.
"""
from environment import Direction, SnakeGame
import random
from collections import deque
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim


def get_state(game):
    """
    Get state of the current game:
    Normalized Head & Food location relative to the game dimensions, and One-Hot Encoder of the direction.
    """
    head = game.head
    food = game.food
    food_dx = food.x - head.x
    food_dy = food.y - head.y
    direction = [game.direction == Direction.UP, game.direction == Direction.DOWN, game.direction == Direction.LEFT, game.direction == Direction.RIGHT]
    state = [head.x / game.w, head.y / game.h,food_dx / game.w, food_dy / game.h, *direction]
    return np.array(state, dtype=np.float32)

class ReplayBuffer:
    """
    Replay buffer for storing experience tuples and use for batch optimization of experience tuples.
    """
    def __init__(self, capacity=100_000):
        """
        Define the capacity of the replay buffer.
        """
        self.buffer = deque(maxlen=capacity)

    def push(self, state, action, reward, next_state, done):
        """
        Push state to the buffer.
        """
        self.buffer.append((state, action, reward, next_state, done))

    def sample(self, batch_size):
        """
        Sample a batch of experience tuples.
        """
        batch = random.sample(self.buffer, batch_size) # Supports random indexing
        states, actions, rewards, next_states, dones = zip(*batch)
        return (np.array(states), np.array(actions), np.array(rewards, dtype=np.float32), np.array(next_states), np.array(dones, dtype=np.float32))

    def __len__(self):
        return len(self.buffer)

class QNet(nn.Module):
    """
    Define DQN, DNN used to estimate Q-values is called a deep Q-network (DQN).
    """
    def __init__(self, state_dim, action_dim):
        """
        Define the neural network architecture - 2 hidden layers (128, 64).
        """
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(state_dim, 128),
            nn.ReLU(),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, action_dim)
        )

    def forward(self, x):
        return self.net(x)

class DQNAgent:
    def __init__(self, state_dim, action_dim):
        """
        Define DQN Agent:
        Model - DQN, Optimizer - Adam, Loss Function - MSE and initialization of the Hyperparametrs.
        Epsilon greedy policy - with decaying epsilon.
        """
        # self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.device = torch.device("cpu")
        self.model = QNet(state_dim, action_dim).to(self.device)
        self.optimizer = optim.Adam(self.model.parameters(), lr=1e-3)
        self.loss_fn = nn.MSELoss()
        self.gamma = 0.9
        self.epsilon = 1.0
        self.epsilon_min = 0.01
        self.epsilon_decay = 0.9995
        self.action_dim = action_dim

    def act(self, state):
        """
        Act with epsilon-greedy policy.
        Returns the index of the highes q_value in case of exploitation (Act Optimally).
        Return random number from the action space in case of exploration.
        """
        if random.random() < self.epsilon:
            return random.randrange(self.action_dim)
        state = torch.tensor(state).unsqueeze(0).to(self.device)
        with torch.no_grad():
            q_values = self.model(state)
        return torch.argmax(q_values).item()

    def train_batch(self, replay, batch_size=500):
        """
        Train the DQN agent on a batch of experiences.
        """
        if len(replay) < batch_size:
            return
        states, actions, rewards, next_states, dones = replay.sample(batch_size)
        states = torch.tensor(states).to(self.device)
        actions = torch.tensor(actions).unsqueeze(1).to(self.device)
        rewards = torch.tensor(rewards).unsqueeze(1).to(self.device)
        next_states = torch.tensor(next_states).to(self.device)
        dones = torch.tensor(dones).unsqueeze(1).to(self.device)
        q_pred = self.model(states).gather(1, actions)
        with torch.no_grad():
            q_next = self.model(next_states).max(1, keepdim=True)[0]
            q_target = rewards + self.gamma * q_next * (1 - dones)
        loss = self.loss_fn(q_pred, q_target)
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()

    def decay_epsilon(self):
        self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)


def train_dqn(episodes=15_000):
    """
    Train DQN during playing.
    """
    game = SnakeGame(dim=(32, 24), speed=0)
    agent = DQNAgent(state_dim=8, action_dim=4)
    replay = ReplayBuffer()
    for episode in range(episodes):
        game.reset()
        state = get_state(game)
        done = False
        total_reward = 0
        while not done:
            action_idx = agent.act(state)
            directions = [Direction.UP, Direction.DOWN, Direction.LEFT, Direction.RIGHT]
            action = directions[action_idx]
            status, done, _ = game.play_step(action)
            next_state = get_state(game)
            reward = -0.01
            if status == game.Status.EAT:
                reward = 10
            elif status in (game.Status.COLLISION, game.Status.TIME_OUT):
                reward = -10
            replay.push(state, action_idx, reward, next_state, done)
            agent.train_batch(replay)
            state = next_state
            total_reward += reward
        agent.decay_epsilon()
        if episode % 100 == 0:
            print(f"Episode {episode:5d} | ε={agent.epsilon:.3f} | reward={total_reward:.1f}")
    return agent

def playsnake(agent):
    game = SnakeGame(dim=(32, 24), speed=10)
    state = get_state(game)
    done = False

    while not done:
        action_idx = agent.act(state)
        directions = [Direction.UP, Direction.DOWN, Direction.LEFT, Direction.RIGHT]
        action = directions[action_idx]
        _, done, score = game.play_step(action)
        state = get_state(game)

    print("Final score:", score)

def main():
    agent = train_dqn()
    playsnake(agent)

if __name__ == "__main__":
    main()