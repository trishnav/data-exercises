"""Train the network on MNIST, keep the best weights, test once, and draw the mistakes. Run: python train.py"""
import copy
import time

import matplotlib.pyplot as plt
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

from digits import HERE, WEIGHTS, make_net, read_mnist

torch.manual_seed(0)
device = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"


def scores_of(net, X):
    net.eval()
    with torch.no_grad():
        return torch.cat([net(part.to(device)).cpu() for part in X.split(1000)])


X, y = read_mnist("train")
X_train, y_train, X_valid, y_valid = X[:55000], y[:55000], X[55000:], y[55000:]
loader = DataLoader(TensorDataset(X_train, y_train), batch_size=128, shuffle=True)

net = make_net().to(device)
optimizer = torch.optim.Adam(net.parameters(), lr=0.001)
loss_fn = nn.CrossEntropyLoss()

best_loss, best_weights, waited = float("inf"), None, 0
start = time.time()
for epoch in range(1, 16):
    net.train()
    for X_batch, y_batch in loader:
        loss = loss_fn(net(X_batch.to(device)), y_batch.to(device))
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
    scores = scores_of(net, X_valid)
    valid_loss = loss_fn(scores, y_valid).item()
    share = (scores.argmax(dim=1) == y_valid).float().mean().item()
    print(f"epoch {epoch:2}  validation loss {valid_loss:.4f}  accuracy {share:.2%}  {time.time() - start:.0f} s")
    if valid_loss < best_loss:
        best_loss, best_weights, waited = valid_loss, copy.deepcopy(net.state_dict()), 0
    else:
        waited += 1
        if waited == 3:
            break

net.load_state_dict(best_weights)
torch.save(net.cpu().state_dict(), WEIGHTS)
net.to(device)

X_test, y_test = read_mnist("t10k")
shares = torch.softmax(scores_of(net, X_test), dim=1)
sure, digit = shares.max(dim=1)
wrong = torch.where(digit != y_test)[0]
print(f"test accuracy {1 - len(wrong) / len(y_test):.2%}, {len(wrong)} mistakes")

pairs = {}
for i in wrong.tolist():
    pair = (y_test[i].item(), digit[i].item())
    pairs[pair] = pairs.get(pair, 0) + 1
for pair in sorted(pairs, key=pairs.get, reverse=True)[:5]:
    print(f"{pair[0]} read as {pair[1]}: {pairs[pair]} times")

# The 24 mistakes the network was most sure about.
worst = wrong[sure[wrong].argsort(descending=True)][:24]
figure, axes = plt.subplots(4, 6, figsize=(9, 7))
for ax in axes.flat:
    ax.axis("off")
for ax, i in zip(axes.flat, worst):
    ax.imshow(X_test[i, 0], cmap="gray_r")
    ax.set_title(f"{y_test[i].item()} read as {digit[i].item()} ({sure[i].item():.0%})", fontsize=9)
figure.suptitle(f"The mistakes it was most sure about, out of {len(wrong)} in 10,000")
figure.tight_layout()
figure.savefig(HERE / "mistakes.png", dpi=110)
