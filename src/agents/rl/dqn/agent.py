from random import Random
from torch import load, inference_mode, float32, tensor

from agents.rl.dqn.dqn import DQN

class DQNAgent:
    def __init__(self, game, weights_file, state_encoder, rng=None):
        self.game = game
        self.network = DQN(9, 9)
        weights = load(weights_file, map_location="cpu", weights_only=True)
        self.network.load_state_dict(weights)
        self.network.eval()
        self.state_encoder = state_encoder
        self.rng = rng if rng is not None else Random()

    def make_move(self):
        valid_actions = self.game.get_legal_actions()
        state = self.state_encoder.encode(self.game)
        with inference_mode():
            q_values = self.network(tensor(state, dtype=float32))
        max_q_value = max(q_values[action] for action in valid_actions)
        best_actions = [action for action in valid_actions if q_values[action] == max_q_value]
        return self.rng.choice(best_actions)
