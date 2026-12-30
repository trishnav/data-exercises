# 08 A convolutional network

A post office wants to read digits by machine and send only the difficult ones to a person. You train a small convolutional network on 3,000 pictures and find out how many a person still has to check.

Fill in the functions in `convnet.py`.

1. `prepare(images)`: `images` is an array with the shape (n, 28, 28) and values from 0 to 255. Return a `torch.float32` tensor with the shape (n, 1, 28, 28) and values from 0 to 1.
2. `flat_size(side, blocks, channels)`: a square picture with `side` pixels goes through `blocks` blocks. Each block has a 3x3 convolution with padding 1, which keeps the size, and pooling by 2, which halves it and rounds down. At the end there are `channels` channels. Return how many numbers are left for one picture.
3. `make_convnet(first=8, second=16)`: return a model with two blocks and a last layer. Block one: a 3x3 convolution with padding 1 from 1 channel to `first` channels, relu, max pooling by 2. Block two: the same from `first` to `second` channels. Then flatten and one linear layer to 10 scores. No softmax.
4. `train(model, X, y, epochs=5, rate=0.003, batch_size=64)`: train with Adam and `nn.CrossEntropyLoss()` on shuffled batches. Return the mean loss of the batches in the last epoch, as a plain number.
5. `read_digits(model, X)`: return two tensors with one value per picture: the digit the model reads, and its softmax share, which says how sure the model is.
6. `most_confused(y, digit)`: `y` holds the true digits and `digit` what the model read. Return a tuple `(true digit, read digit, how often)` for the most common mistake, or `None` if there is no mistake.
7. `send_to_human(y, digit, sure, cutoff)`: a person checks every picture where `sure` is below `cutoff`. Return a tuple: the share of all pictures that the person checks, and the accuracy of the model on the rest.

## Test it

```bash
pytest nn/08_convnet
```

Only the first test runs at the start. When it passes, open `test_convnet.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped. The test that trains the network can take ten seconds or more.

## Hints

- `unsqueeze(1)` adds the missing dimension for the channel.
- Use question 2 inside question 3 for the size of the linear layer.
- `shares.max(dim=1)` gives back two things: the biggest value of each row, and its position.
- For question 6, count the pairs in a dictionary. `zip(a.tolist(), b.tolist())` walks through two lists side by side.
