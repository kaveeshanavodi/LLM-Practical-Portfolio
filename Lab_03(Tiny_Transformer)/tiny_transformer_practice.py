import math
import json
from pathlib import Path
import torch
from torch import nn
import torch.nn.functional as F
import matplotlib.pyplot as plt
from datasets import load_dataset, Dataset
from itertools import islice

torch.manual_seed(42)
device = "cuda" if torch.cuda.is_available() else "cpu"
print("Device:", device)

# Load a small number of TinyStories
# Stream only a small sample of TinyStories
stream = load_dataset( "roneneldan/TinyStories", split="train", streaming=True )

stories = Dataset.from_list(list(islice(stream, 150)))
print("Example story:", stories[0]["text"][:300])
print("Story length:", len(stories[0]["text"]))
parts = stories.train_test_split(test_size=0.1, seed=42)
train_text = "\n".join(parts["train"]["text"])
val_text = "\n".join(parts["test"]["text"])

# Character tokenizer
chars = sorted(set(train_text + val_text))
stoi = {c: i for i, c in enumerate(chars)}
itos = {i: c for i, c in enumerate(chars)}
encode = lambda s: [stoi[c] for c in s]
decode = lambda ids: "".join(itos[int(i)] for i in ids)
train_data = torch.tensor(encode(train_text), dtype=torch.long)
val_data = torch.tensor(encode(val_text), dtype=torch.long)
vocab_size = len(chars)

# Next character training examples
block_size = 48
batch_size = 16

def get_batch(source):
    starts = torch.randint(len(source) - block_size - 1, (batch_size,))
    x = torch.stack([source[i:i + block_size] for i in starts])
    y = torch.stack([source[i + 1:i + block_size + 1] for i in starts])
    return x.to(device), y.to(device)

# Transformer - embeddings, masked attention, feed-forward, residuals, norms
embed_dim = 48
heads = 2
layers = 1
class TinyTransformer(nn.Module):
    def __init__(self):
        super().__init__()
        self.token_emb = nn.Embedding(vocab_size, embed_dim)
        self.pos_emb = nn.Embedding(block_size, embed_dim)
        layer = nn.TransformerEncoderLayer(
            d_model=embed_dim, nhead=heads,
            dim_feedforward=96, batch_first=True
        )
        self.blocks = nn.TransformerEncoder(layer, num_layers=layers)
        self.head = nn.Linear(embed_dim, vocab_size)

    def forward(self, x):
        length = x.shape[1]
        positions = torch.arange(length, device=x.device)
        hidden = self.token_emb(x) + self.pos_emb(positions)
        mask = torch.triu(torch.ones(length, length, device=x.device), diagonal=1).bool()
        return self.head(self.blocks(hidden, mask=mask))

model = TinyTransformer().to(device)
optimizer = torch.optim.AdamW(model.parameters(), lr=0.001)

@torch.no_grad()
def evaluate(source):
    model.eval()
    losses = []
    for _ in range(5):
        x, y = get_batch(source)
        logits = model(x)
        losses.append(F.cross_entropy(logits.reshape(-1, vocab_size), y.reshape(-1)).item())
    return sum(losses) / len(losses)

# Train & record both losses
train_history = []
val_history = []
for epoch in range(4):
    model.train()
    for step in range(30):
        x, y = get_batch(train_data)
        logits = model(x)
        loss = F.cross_entropy(logits.reshape(-1, vocab_size), y.reshape(-1))
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
    train_loss = evaluate(train_data)
    val_loss = evaluate(val_data)
    train_history.append(train_loss)
    val_history.append(val_loss)
    print(f"Epoch {epoch + 1}: train={train_loss:.3f}, validation={val_loss:.3f}")

# Plot & evaluate 
Path("results").mkdir(exist_ok=True)
plt.plot(train_history, label="Train")
plt.plot(val_history, label="Validation")
plt.xlabel("Epoch")
plt.ylabel("Cross-entropy loss")
plt.legend()
plt.tight_layout()
plt.savefig("results/loss_curve.png")
plt.close()
print("Validation perplexity:", math.exp(min(val_history[-1], 20)))

prompt = "Once upon a time"
ids = torch.tensor([encode(prompt)], device=device)
model.eval()
with torch.no_grad():
    for _ in range(100):
        scores = model(ids[:, -block_size:])[:, -1, :]
        next_id = torch.multinomial(torch.softmax(scores, dim=-1), 1)
        ids = torch.cat([ids, next_id], dim=1)
generated = decode(ids[0].tolist())
print("Generated story:\n", generated)
Path("results/generated_story.txt").write_text(generated, encoding="utf-8")
config = {"embed_dim": embed_dim, "heads": heads, "layers": layers, "block_size": block_size}
Path("results/config.json").write_text(json.dumps(config, indent=2), encoding="utf-8")
torch.save(model.state_dict(), "tiny_transformer.pt")
