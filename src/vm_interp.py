import random


def generate_opcode_table(seed):
    #
    rng = random.Random(seed)
    values = list(range(256))
    rng.shuffle(values)
    return values


def generate_chain_seed(seed):
    #
    def splitmix(s):
        s = (s + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
        s = ((s ^ (s >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
        s = ((s ^ (s >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
        return s ^ (s >> 31)
    state = []
    s = seed
    for _ in range(4):
        s = (s + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
        state.append(splitmix(s))
    return state
