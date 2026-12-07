# Week 1 — Generative Models

[Lab 1](lab1.ipynb) compares a VAE and two GAN configurations on MNIST, including latent sampling experiments, training losses, and FID. [Reflection](reflection.md) discusses model choice and evaluation. [Homework](homework/notebook.ipynb) extends the VAE to FashionMNIST and compares standard GAN, unbalanced GAN, and WGAN-GP training. The unbalanced GAN receives a lower FID than the standard GAN and generates many repeated ones; WGAN-GP gives the lowest homework FID and broader recognizable digit coverage. The conditional GAN attempt shows weak label control. The [decision memo](homework/memo.md) proposes a conditional VAE study for retinal image augmentation. Both notebooks use PyTorch and a Colab GPU runtime.

![MNIST VAE samples](images/vae_samples.png)
