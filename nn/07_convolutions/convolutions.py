"""Slide small filters over pictures. Look at README.md for the details of each question."""
import gzip

import numpy as np

VERTICAL = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])
HORIZONTAL = np.array([[-1, -1, -1], [0, 0, 0], [1, 1, 1]])


# Q1
def read_images(path):
    """Read an MNIST picture file. Return an array with the shape (number of pictures, 28, 28)."""
    pass


# Q2
def one_step(patch, kernel):
    """Lay the kernel on a patch of the same size: multiply cell by cell and add everything up."""
    pass


# Q3
def pad(image, border):
    """Return the image with a border of zeros, `border` pixels wide, on all four sides."""
    pass


# Q4
def output_size(size, kernel, stride=1, padding=0):
    """Return how many steps a kernel can take along one side of the image."""
    pass


# Q5
def convolve(image, kernel, stride=1, padding=0):
    """Slide the square kernel over the image. Return the table of answers."""
    pass


# Q6
def max_pool(image, size=2):
    """Cut the image into squares of size x size and keep the biggest value of each."""
    pass


# Q7
def most_upright(images, labels):
    """Return the digit with the largest share of vertical edges."""
    pass
