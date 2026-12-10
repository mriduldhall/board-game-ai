from random import choice
from copy import deepcopy
from torch import optim, tensor, float32, long, nn, save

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
        self.optimise_counter = 0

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
            self.optimise_batch()

    def optimise_batch(self):
        if len(self.replay_buffer) < 32:
            return

        batch = self.replay_buffer.sample(32)
        states = tensor([t.state for t in batch], dtype=float32)
        actions = tensor([t.action for t in batch], dtype=long)

        q_values = self.online_network(states)
        predictions = q_values.gather(1, actions.unsqueeze(1)).squeeze(1)

        targets = []
        for transition in batch:
            if transition.game_completed:
                targets.append(transition.reward)
            else:
                next_state_tensor = tensor(transition.next_state, dtype=float32).unsqueeze(0)
                next_q_values = self.target_network(next_state_tensor)
                next_q_values = next_q_values[0, list(transition.next_legal_actions)]
                next_best_q_value = next_q_values.max().item()
                target = transition.reward - 0.9 * next_best_q_value
                targets.append(target)

        targets = tensor(targets, dtype=float32)

        loss = nn.functional.smooth_l1_loss(predictions, targets)

        self.optimiser.zero_grad()
        loss.backward()
        self.optimiser.step()

        self.optimise_counter += 1
        if self.optimise_counter % 25 == 0:
            self.target_network.load_state_dict(self.online_network.state_dict())

    def run_training(self, num_episodes):
        for episode in range(num_episodes):
            self.collect_episode()

        save(self.online_network.state_dict(), "tic_tac_toe_dqn.pt")
