Preliminary Experimental Results

A simulated Shepp–Logan phantom was used to explore image denoising and image quality assessment.

Evaluation Metrics

- PSNR (Peak Signal-to-Noise Ratio): Measures pixel-level reconstruction error.
- SSIM (Structural Similarity Index): Evaluates structural similarity between the reference and processed images.

Results

Method| PSNR (dB)| SSIM
Noisy Image| 23.43| 0.3221
Gaussian Filter| 22.85| 0.4792
Median Filter| 21.11| 0.6464
Bilateral Filter| 28.13| 0.4621

Observations

- Bilateral filtering achieved the highest PSNR of 28.13 dB.
- Median filtering achieved the highest SSIM of 0.6464.
- Different denoising methods exhibit different trade-offs between pixel-level error and structural similarity.

Limitations

This experiment uses a simulated phantom and synthetic Gaussian noise. Results are preliminary and may not generalize to real CT scans. Further experiments with real or validated simulated CT datasets and additional noise models are needed.

Output

See "Denoising Comparison Graph" (denoising_comparison.png) and "Image Quality Metrics" (image_quality_metrics.csv).
