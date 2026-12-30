# 07 Convolutions

You slide a small filter over a picture, cell by cell, with your own loops. Then you use it to answer a question about handwriting: which digit is made of upright lines?

Fill in the functions in `convolutions.py`. The filters `VERTICAL` and `HORIZONTAL` are already there. All kernels are square.

1. `read_images(path)`: read a picture file from `data/digits`. Return an array with the shape (number of pictures, 28, 28).
2. `one_step(patch, kernel)`: both have the same shape. Multiply them cell by cell and return the sum.
3. `pad(image, border)`: return a bigger image with `border` rows or columns of zeros on each of the four sides.
4. `output_size(size, kernel, stride=1, padding=0)`: one side of the image has `size` pixels, one side of the kernel has `kernel`. Return how many places the kernel visits along this side.
5. `convolve(image, kernel, stride=1, padding=0)`: add the padding, slide the kernel over the image, and return the table with all answers. The test compares it with PyTorch.
6. `max_pool(image, size=2)`: cut the image into squares of `size` x `size` pixels and return a table with the biggest value of each square. Leave out rows and columns at the end that don't fill a square.
7. `most_upright(images, labels)`: divide each picture by 255 first. For each digit, add up the absolute values of the answers of `VERTICAL` over all its pictures, and do the same for `HORIZONTAL`. The share of vertical edges is vertical / (vertical + horizontal). Return the digit with the biggest share.

## Test it

```bash
pytest nn/07_convolutions
```

Only the first test runs at the start. When it passes, open `test_convolutions.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- The lesson Layers and the Forward Pass shows how to read the picture files.
- In question 3, start with `np.zeros` of the bigger shape and put the image into the middle with a slice.
- In question 5, the kernel at place `(r, c)` starts at row `r * stride` and column `c * stride`. Use questions 2, 3 and 4.
- A dictionary with one share per digit makes the end of question 7 easy: `max(shares, key=shares.get)` returns the key with the biggest value.
