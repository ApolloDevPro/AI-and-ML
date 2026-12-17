# 1. Generate Image Patch (10 marks): Create a synthetic 6 x 6 x 3 RGB image (uint8) with random values between 0 and 255. Boost the Green channel of the top-left 3 x 3 quadrant by adding 40 (use np.clip(..., 0, 255) so uint8 values do not wrap around).
# 2. Classify Pixel Intensity (10 marks): Calculate the per-pixel grayscale brightness (mean across the 3 RGB channels, producing a 6 x 6 array) and classify every pixel using np.where() into 'Dark' (< 85), 'Mid' (85–170), or 'Bright' (> 170).
# 3. Color Distance Check (10 marks): Flatten the 6 x 6 x 3 image into 36 RGB vectors of shape (36, 3) and compute the Euclidean distance from each of the 36 pixels to pure white [255, 255, 255], printing the index and distance of the closest pixel (np.argmin()).

import numpy as np

# 1. Generate & modify 3D image array 
rng = np.random.default_rng(42)
image = rng.integers(0, 256, size=(6, 6, 3), dtype=np.uint8)
boosted_green = np.clip(image[:3, :3, 1].astype(np.int16) + 40, 0, 255)
image[:3, :3, 1] = boosted_green.astype(np.uint8)

# 2. Classify pixel brightness with np.where() 
brightness = image.mean(axis=2)
pixel_classes = np.where(
    brightness < 85, "Dark",
    np.where(brightness <= 170, "Mid", "Bright")
)

# 3. Euclidean distance to pure white [255, 255, 255] 
pixels_flat = image.reshape(-1, 3).astype(np.float64)
white = np.array([255.0, 255.0, 255.0])
distances = np.sqrt(np.sum((pixels_flat - white) ** 2, axis=1))
closest_idx = np.argmin(distances)

print("Pixel brightness classes (6x6):\n", pixel_classes)
print(f"Closest pixel to white: index {closest_idx}, distance = {distances[closest_idx]:.2f}")
