from random import Random

class ReplayBuffer:
    def __init__(self, capacity, rng=None):
        if capacity <= 0:
            raise ValueError("Capacity must be a positive integer.")

        self.capacity = capacity
        self.buffer = []
        self.position = 0
        self.rng = rng if rng is not None else Random()

    def save_transition(self, transition):
        if len(self.buffer) < self.capacity:
            self.buffer.append(None)
        self.buffer[self.position] = transition
        self.position = (self.position + 1) % self.capacity

    def sample(self, batch_size):
        return self.rng.sample(self.buffer, batch_size)

    def __len__(self):
        return len(self.buffer)
