from random import choice
from copy import deepcopy
from torch import optim

from agents.rl.dqn.replay import ReplayBuffer
from agents.rl.dqn.transition import Transition
from agents.rl.policies.rewards.outcome import OutcomeReward

class DQNTrainer:
    def __init__(self, game_constructor, state_encoder, network):
        self.game_constructor = game_constructor
        self.state_encoder = state_encoder
        self.replay_buffer = ReplayBuffer(1000)
        self.online_network = network
        self.target_network = deepcopy(network)
        self.target_network.requires_grad_(False)
        self.target_network.eval()
        self.optimiser = optim.Adam(self.online_network.parameters(), lr=0.001)

    def collect_episode(self):
        game = self.game_constructor()

        while game.check_end() is False:
            state = self.state_encoder.encode(game)
            action = choice(game.get_legal_actions())
            player = game.current_player

            game.make_move(action)

            reward = OutcomeReward().get_reward(game, player)
            game_completed = game.check_end()

            next_state = self.state_encoder.encode(game) if not game_completed else None
            next_legal_actions = game.get_legal_actions() if not game_completed else []

            transition = Transition(state, action, reward, next_state, game_completed, next_legal_actions)
            self.replay_buffer.save_transition(transition)
