import imageio.v2 as iio
import numpy as np
from PIL import Image

filenames = ['Cat_Image1.png', 'Cat_Image2.png']
images = []

# pakai ukuran gambar pertama sebagai acuan
base_img = Image.open(filenames[0])
target_size = base_img.size

for fname in filenames:
    img = Image.open(fname).resize(target_size)   # resize biar ukuran seragam
    images.append(np.array(img))                 # konversi ke numpy array

# simpan sebagai GIF
iio.mimsave("cat.gif", images, duration=500, loop=0)