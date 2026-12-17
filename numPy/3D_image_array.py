#1. Create a 4 x 4 x 3 array (dtype=np.uint8) filled with random integers from 0 to 255 using np.random.default_rng(10).
#2. Extract the Red channel into a 2D array named red_channel.
#3. Set the Blue channel of the bottom-right 2 x 2 region to 255 (maximum intensity).
#4. Compute the mean brightness across all pixels and channels

import numpy as np

rng = np.random.default_rng(10)
img = rng.integers(0, 256, size=(4, 4, 3), dtype=np.uint8)  # 5 marks

red_channel = img[:, :, 0]                                 # 5 marks
img[-2:, -2:, 2] = 255                                     # 6 marks
mean_brightness = img.mean()                               # 4 marks

print("Red channel shape:", red_channel.shape)
print("Modified blue corner:\n", img[-2:, -2:, 2])
print("Mean brightness:", round(mean_brightness, 2))
