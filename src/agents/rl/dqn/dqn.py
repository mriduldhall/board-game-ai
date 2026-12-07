import torch.nn as nn

class DQN(nn.Module):
    def __init__(self, state_size, action_size):
        super(DQN, self).__init__()
        self.layer_one = nn.Linear(state_size, 64)
        self.layer_two = nn.Linear(64, 64)
        self.layer_three = nn.Linear(64, action_size)

    def forward(self, x):
        x = nn.functional.relu(self.layer_one(x))
        x = nn.functional.relu(self.layer_two(x))
        return self.layer_three(x)
