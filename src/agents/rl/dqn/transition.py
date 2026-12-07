class Transition:
    def __init__(self, state, action, reward, next_state, game_completed, next_legal_actions):
        self.state = state
        self.action = action
        self.reward = reward
        self.next_state = next_state
        self.game_completed = game_completed
        self.next_legal_actions = tuple(next_legal_actions)
