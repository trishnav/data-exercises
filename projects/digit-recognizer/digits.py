"""Shared parts: read MNIST, build the network, prepare a photo, read a digit."""
import gzip
from pathlib import Path

import numpy as np
import torch
from PIL import Image, ImageOps
from torch import nn

HERE = Path(__file__).resolve().parent
DATA = HERE.parent.parent / "data" / "digits"  # in your own repository: HERE / "data"
WEIGHTS = HERE / "digits.pt"


def read_mnist(name):
    """name is "train" or "t10k". Return pictures as (n, 1, 28, 28) from 0 to 1, and labels."""
    with gzip.open(DATA / f"{name}-images-idx3-ubyte.gz") as f:
        images = np.frombuffer(f.read(), np.uint8, offset=16).reshape(-1, 1, 28, 28)
    with gzip.open(DATA / f"{name}-labels-idx1-ubyte.gz") as f:
        labels = np.frombuffer(f.read(), np.uint8, offset=8)
    return torch.tensor(images / 255, dtype=torch.float32), torch.tensor(labels, dtype=torch.int64)


def make_net():
    return nn.Sequential(
        nn.Conv2d(1, 16, kernel_size=3, padding=1),
        nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Conv2d(16, 32, kernel_size=3, padding=1),
        nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Flatten(),
        nn.Dropout(0.3),
        nn.Linear(7 * 7 * 32, 64),
        nn.ReLU(),
        nn.Linear(64, 10),
    )


def load_net():
    net = make_net()
    net.load_state_dict(torch.load(WEIGHTS, map_location="cpu", weights_only=True))
    net.eval()
    return net


def squeeze(picture):
    """The careless way: shrink the whole photo to 28x28 and swap light and dark."""
    grey = np.array(picture.convert("L").resize((28, 28)), dtype=float)
    return (255 - grey) / 255


def prepare(picture):
    """Make a photo of a dark digit on light paper look like MNIST. Return a 28x28 array from 0 to 1."""
    picture = ImageOps.exif_transpose(picture).convert("L")
    picture.thumbnail((400, 400))
    ink = 255 - np.array(picture, dtype=float)

    # Paper becomes 0. Only what is clearly darker than the paper stays.
    paper = np.median(ink)
    darkest = np.percentile(ink, 99.5)
    if darkest - paper < 30:
        raise ValueError("No clear digit found. Use a dark pen on light paper, and fill more of the picture.")
    ink = np.clip((ink - paper) / (darkest - paper), 0, 1)
    ink[ink < 0.35] = 0

    # Cut out the digit and make its longer side 20 pixels.
    rows, columns = np.where(ink > 0)
    ink = ink[rows.min():rows.max() + 1, columns.min():columns.max() + 1]
    height, width = ink.shape
    scale = 20 / max(height, width)
    size = (max(1, round(width * scale)), max(1, round(height * scale)))
    small = Image.fromarray((ink * 255).astype(np.uint8)).resize(size, Image.Resampling.LANCZOS)
    small = np.array(small, dtype=float) / 255
    small = small / small.max()

    # Put it in the 28x28 square so that its centre of mass is in the middle.
    height, width = small.shape
    total = small.sum()
    middle_row = (small.sum(axis=1) * np.arange(height)).sum() / total
    middle_column = (small.sum(axis=0) * np.arange(width)).sum() / total
    top = min(max(round(13.5 - middle_row), 0), 28 - height)
    left = min(max(round(13.5 - middle_column), 0), 28 - width)
    square = np.zeros((28, 28))
    square[top:top + height, left:left + width] = small
    return square


def read_digit(net, square):
    """Return ten shares, one per digit, for a 28x28 array."""
    X = torch.tensor(square, dtype=torch.float32).reshape(1, 1, 28, 28)
    with torch.no_grad():
        return torch.softmax(net(X), dim=1)[0].numpy()
