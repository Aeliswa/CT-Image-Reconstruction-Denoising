
"""
Basic image denoising methods for CT image analysis.
"""

import cv2


def apply_gaussian_denoising(image):
    """Apply Gaussian blur to reduce image noise."""
    return cv2.GaussianBlur(image, (5, 5), 0)


def apply_median_denoising(image):
    """Apply median filtering to reduce noise."""
    return cv2.medianBlur(image, 5)


def apply_bilateral_denoising(image):
    """Reduce noise while preserving image edges."""
    return cv2.bilateralFilter(image, 9, 75, 75)
  
