from pathlib import Path
from random import randint, seed
import numpy as np
import collections
import skimage.io as ski

words = Path("STEGosaurus.txt").read_text().split(" ")
word_count = collections.Counter(words)
total = word_count.values()

image = np.zeros((224, 224, 3), dtype=np.uint8)

img = ski.imsave("qrcode.png", image)
