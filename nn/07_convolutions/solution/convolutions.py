"""Slide small filters over pictures. Look at README.md for the details of each question."""
import gzip

import numpy as np

VERTICAL = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])
HORIZONTAL = np.array([[-1, -1, -1], [0, 0, 0], [1, 1, 1]])


# Q1
def read_images(path):
    """Read an MNIST picture file. Return an array with the shape (number of pictures, 28, 28)."""
    with gzip.open(path) as f:
        return np.frombuffer(f.read(), np.uint8, offset=16).reshape(-1, 28, 28)


# Q2
def one_step(patch, kernel):
    """Lay the kernel on a patch of the same size: multiply cell by cell and add everything up."""
    return (patch * kernel).sum()


# Q3
def pad(image, border):
    """Return the image with a border of zeros, `border` pixels wide, on all four sides."""
    rows, columns = image.shape
    bigger = np.zeros((rows + 2 * border, columns + 2 * border))
    bigger[border:border + rows, border:border + columns] = image
    return bigger


# Q4
def output_size(size, kernel, stride=1, padding=0):
    """Return how many steps a kernel can take along one side of the image."""
    return (size + 2 * padding - kernel) // stride + 1


# Q5
def convolve(image, kernel, stride=1, padding=0):
    """Slide the square kernel over the image. Return the table of answers."""
    k = len(kernel)
    rows = output_size(image.shape[0], k, stride, padding)
    columns = output_size(image.shape[1], k, stride, padding)
    image = pad(image, padding)
    out = np.zeros((rows, columns))
    for r in range(rows):
        for c in range(columns):
            top, left = r * stride, c * stride
            out[r, c] = one_step(image[top:top + k, left:left + k], kernel)
    return out


# Q6
def max_pool(image, size=2):
    """Cut the image into squares of size x size and keep the biggest value of each."""
    rows, columns = image.shape[0] // size, image.shape[1] // size
    out = np.zeros((rows, columns))
    for r in range(rows):
        for c in range(columns):
            out[r, c] = image[r * size:(r + 1) * size, c * size:(c + 1) * size].max()
    return out


# Q7
def most_upright(images, labels):
    """Return the digit with the largest share of vertical edges."""
    shares = {}
    for digit in range(10):
        vertical = horizontal = 0
        for image in images[labels == digit]:
            image = image / 255
            vertical += np.abs(convolve(image, VERTICAL)).sum()
            horizontal += np.abs(convolve(image, HORIZONTAL)).sum()
        shares[digit] = vertical / (vertical + horizontal)
    return max(shares, key=shares.get)
