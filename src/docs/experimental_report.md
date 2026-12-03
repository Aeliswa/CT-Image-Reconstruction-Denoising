CT Image Reconstruction and Denoising: Preliminary Experimental Study

1. Introduction

Computational imaging combines mathematical reconstruction and image processing to obtain meaningful image representations from measured data. This project explores basic CT image reconstruction and denoising techniques using Python.

2. Objectives

- Generate a simulated CT phantom.
- Obtain projection data using the Radon transform.
- Reconstruct an image using Filtered Back Projection (FBP).
- Investigate Gaussian, Median and Bilateral denoising.
- Evaluate image quality using PSNR and SSIM.

3. Methodology

A Shepp–Logan phantom was generated and resized to 128 × 128 pixels.

Projection data were generated using the Radon transform over 180 angular positions. The image was reconstructed using filtered back-projection with a ramp filter.

Synthetic Gaussian noise was added to the reference phantom. Three denoising techniques were evaluated:

- Gaussian filtering
- Median filtering
- Bilateral filtering

PSNR and SSIM were used to compare processed images against the original phantom.

4. Results

Method| PSNR (dB)| SSIM
Noisy| 23.43| 0.3221
Gaussian| 22.85| 0.4792
Median| 21.11| 0.6464
Bilateral| 28.13| 0.4621

Bilateral filtering produced the highest PSNR, while Median filtering produced the highest SSIM.

5. Discussion

The results indicate that denoising performance depends on the evaluation metric. A method that reduces pixel-level error may not preserve structural similarity to the same extent.

Further investigation is required to determine how filter parameters, noise characteristics and reconstruction methods influence image quality.

6. Limitations

This study uses a simulated phantom and synthetic noise rather than clinical CT data. The experiment is intended for academic learning and preliminary computational imaging investigation.

7. Future Work

- Evaluate additional noise models.
- Explore iterative reconstruction approaches.
- Investigate deep learning-based denoising.
- Compare reconstruction quality under different projection angles.
- Evaluate additional image quality metrics.

8. Technologies

Python, NumPy, OpenCV, Matplotlib, Scikit-image and Google Colab.
