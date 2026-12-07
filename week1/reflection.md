# Lab 1 Reflection

## 1. Model choice for 300 pneumonia scans

I would choose a compact VAE for an initial augmentation study using the 300 labelled chest scans. Its reconstruction objective provides a direct training signal for every image, and the KL term encourages alignment with a defined sampling distribution. This makes the experiment easier to inspect. The intended benefit would be additional variation around the observed cases.

The first concern is loss of subtle pathology. Pixel reconstruction can average fine details, including weak opacities that matter for early pneumonia. The model may also reproduce the narrow acquisition conditions represented by the 300 scans. A visually plausible chest image therefore needs separate assessment of its disease content and clinical label.

I would split data by patient before fitting the generator, inspect synthetic scans with a radiologist, and evaluate classifier sensitivity on independent real patients. The baseline would use real images with conventional augmentation. The augmented condition would add synthetic training images while keeping the classifier protocol fixed. Additional disease-negative examples would be needed to evaluate false positives. Deployment would depend on evidence that this process improves detection without erasing clinically important variation.

## 2. Interpreting the hypothetical FID decrease

In the hypothetical example, the FID decrease from 45 to 22 accompanies a documented loss of digit variety; this lower score reports improved aggregate feature similarity, and the repeated outputs remain evidence that the generator provides inadequate coverage of the classes needed for a useful augmentation dataset in this particular application.

FID compares the means and covariances of image features, so changes in diversity can influence the score through both quantities; these moments provide an incomplete description of the underlying distributions, and a small evaluation sample can also produce estimation noise that makes the reported improvement a poor guide to overall generative performance.

I would examine fifty generated digits for recognizable classes, repeated shapes, and unreadable outputs, keeping the real reference set, sample count, and preprocessing fixed across models; the production decision would depend on useful variation across classes and credible individual images, with the hypothetical FID improvement serving as one part of that assessment.

## 3. A production scenario favoring a VAE

I would choose a VAE for an on-device interface that creates low-resolution handwritten digit examples during an interactive handwriting lesson. The device has a small memory budget, no reliable network connection, and a response deadline that allows a single compact decoder pass. Users can move sliders through a latent representation and immediately see changes in stroke shape and thickness. Smooth variation and predictable latency are useful properties for this application.

A small VAE decoder maps each latent vector directly to an image. Its model size and execution cost can be measured on the target device, and its latent coordinates provide a simple interface for interpolation. The application can tolerate soft edges because it teaches broad shape variation at low resolution.

The diffusion candidate would be rejected if its measured sampling procedure exceeded the latency or memory budget. Iterative denoising adds repeated computation, and optimization would become an additional engineering task. The decision rests on measured resource use and the educational need for immediate interaction.

## 4. The role of reparameterization

Reparameterization expresses a latent sample as the predicted mean plus the predicted standard deviation multiplied by independent standard normal noise. This separates randomness from the encoder parameters and creates a differentiable path for reconstruction gradients. Both the predicted mean and variance can then learn from the reconstruction objective. The KL term separately encourages the encoded distribution to stay near the standard normal prior used for generation.

Replacing the sampled vector with the mean makes the encoding path deterministic. Reconstruction gradients still reach the mean, and the variance receives gradients from KL regularization. The decoder learns to reconstruct mean encodings without exposure to the sampled uncertainty. Random latent inputs can still produce new images.

The five-epoch comparison uses identical prior samples across the three models. The mean-only variant produces different digit shapes, with several irregular outlines and strongly saturated white strokes. Removing KL produces much darker, blurrier prior samples. These observations support the roles of sampling and prior alignment in useful generation.
