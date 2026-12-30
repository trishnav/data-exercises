# Which digit did I write?

Shops, banks and post offices still get numbers written by hand, and somebody has to type them. This project trains a small neural network to read one handwritten digit, and then asks a harder question: does it still work on a photo that you take yourself?

**Answer:** on the 10,000 MNIST test pictures it reads 99.0% correctly. On photos it depends almost completely on how the picture is prepared. The same 20 pictures gave 5 right answers when they were only shrunk to 28x28, and 20 when the digit was cut out, resized and centred like the training pictures.

![Mistakes on the test pictures](mistakes.png)

## What is in here

- `digits.py`: reads MNIST, builds the network, prepares a photo
- `train.py`: trains, keeps the best weights, tests once, draws the mistakes
- `digits.pt`: the trained weights, 0.4 MB
- `try_mine.py`: reads every picture in `my_digits/`
- `app.py`: a small Streamlit page to upload a photo
- `draw_samples.py`: draws the 20 pictures in `my_digits/`

## The network

Two blocks of 3x3 convolution, relu and pooling (16 and 32 filters), dropout, then two linear layers. It has 105,866 parameters. I trained it on 55,000 pictures with Adam and stopped when the loss on 5,000 validation pictures had not improved for 3 epochs. That was after 9 epochs and about two minutes on 4 processor cores, without a GPU.

## What it gets wrong

100 of 10,000 test pictures. The most common mistake is a 2 read as a 7 (6 times). Many of these pictures are hard for people too. More worrying: it read one 6 as a 1 and was almost 100% sure. "Sure" does not mean "right".

## What happens outside the test set

| Change to the pictures | Accuracy |
|---|---|
| test pictures as they are | 99.0% |
| turned by 30 degrees to the left | 83.3% |
| moved 4 pixels to the right | 69.3% |
| shrunk to half the size | 57.7% |
| light and dark swapped | 33.5% |

The network learned what MNIST looks like, not what a digit is. Every MNIST digit is light on dark, about 20 pixels high and centred, so `prepare` in `digits.py` does the same to a photo.

## Limits

- **The 20 pictures in `my_digits/` are drawn by a program, not by a person.** They are cleaner than real photos, so 20 of 20 says little about your handwriting. Replace them with your own.
- With a hard shadow over half of the picture, only 14 of the 20 were right. Turned by 45 degrees, 15.
- It reads one digit at a time, dark pen on light paper. It always answers with a digit, even for a photo of something else.

## Run it

```bash
pip install -r requirements.txt -r requirements-ml.txt -r requirements-torch.txt
cd projects/digit-recognizer
python train.py
python try_mine.py
streamlit run app.py
```

Run the first line in the `data-exercises` folder. `train.py` reads `../../data/digits`.

## Data

MNIST by Yann LeCun, Corinna Cortes and Christopher Burges, licence [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Unchanged. `mistakes.png` shows pictures from it and has the same licence.
