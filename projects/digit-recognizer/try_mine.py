"""Read the pictures in my_digits/. The first character of a file name is the right digit. Run: python try_mine.py"""
from PIL import Image

from digits import HERE, load_net, prepare, read_digit, squeeze

net = load_net()
files = sorted(path for path in (HERE / "my_digits").iterdir() if path.suffix.lower() in (".png", ".jpg", ".jpeg"))
right = {"squeezed": 0, "prepared": 0}
print("file       squeezed     prepared")
for path in files:
    picture = Image.open(path)
    line = f"{path.name:10}"
    for way, square in (("squeezed", squeeze(picture)), ("prepared", prepare(picture))):
        shares = read_digit(net, square)
        digit = int(shares.argmax())
        good = digit == int(path.name[0])
        right[way] += good
        line += f" {digit} {shares[digit]:4.0%} {'ok   ' if good else 'WRONG'}"
    print(line)
print(f"right: {right['squeezed']} of {len(files)} squeezed, {right['prepared']} of {len(files)} prepared")
