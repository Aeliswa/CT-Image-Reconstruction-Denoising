"""
Basic CT reconstruction utilities.

This module introduces filtered back-projection
using simulated projection data.
"""

import numpy as np
from skimage.transform import radon, iradon


def generate_sinogram(image, angles=None):
    """Generate projection data from a 2D image."""
    if angles is None:
        angles = np.linspace(0, 180, 180, endpoint=False)

    sinogram = radon(image, theta=angles, circle=True)
    return sinogram, angles


def reconstruct_image(sinogram, angles):
    """Reconstruct an image using filtered back-projection."""
    reconstruction = iradon(
        sinogram,
        theta=angles,
        filter_name="ramp",
        circle=True
    )

    return reconstruction
  
