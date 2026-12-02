


"""
Preprocessing utilities for CT image analysis.
"""

import cv2
import numpy as np


def load_ct_image(image_path):
    """Load a CT image in grayscale."""
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

    if image is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")

    return image


def normalize_image(image):
    """Normalize image values to the range 0–1."""
    image = image.astype(np.float32)
    return image / 255.0
