"""Check planned exposure before filtering. No model training."""
rows_per_pair = 4040
directions = 2
pairs = 2
batch = 16
epochs = 3
seeds = (42, 43, 44)
steps, leftover = divmod(rows_per_pair * directions, batch)
if leftover:
    raise ValueError("Specify how to handle partial batches before training")
per_adapter = steps * epochs
shared = steps * pairs * epochs
assert shared == pairs * per_adapter
print("Per separate adapter:", per_adapter)
print("Shared adapter:", shared)
print("Adapters across all seeds:", (pairs + 1) * len(seeds))
print("Total planned optimizer steps across B and C:", 2 * shared * len(seeds))
