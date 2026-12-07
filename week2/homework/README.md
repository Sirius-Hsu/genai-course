# FashionMNIST Diffusion

This project trains three U-Net DDPMs with linear, cosine, and modified cosine noise schedules. Each model runs for 40 epochs. Comparisons use 5 × 5 sample grids, FID at epochs 20 and 40, and training time.

A class-conditional extension adds label embeddings and uses 15% unconditional batch dropout. It generates T-shirts and sneakers with classifier-free guidance and compares guidance scales 1, 3, 7, and 15.

The most surprising result was the change in schedule rankings. Standard cosine led linear at epoch 20 on both datasets, and linear led at each dataset's final checkpoint. Modified cosine achieved the lowest final FashionMNIST FID in this run. Increasing guidance to 15 also distorted the shirt neckline and elongated the sneaker, making the cost of strong guidance visible.

`notebook.ipynb` contains the experiments, `images/` contains the generated figures, and `memo.md` evaluates two approaches for a one-second image-generation service.
