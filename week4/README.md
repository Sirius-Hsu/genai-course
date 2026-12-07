# Week 4 — Generative AI for Images

| Product photography | Landscape | Macro photography |
| --- | --- | --- |
| ![Blue ceramic mug](images/domain_product.png) | ![Alpine lake](images/domain_landscape.png) | ![Honeybee at CFG 7.5](images/cfg_7.5.png) |

SDXL experiments examine prompt guidance, negative prompts, sampling, Canny conditioning, and DDIM latent interpolation. The saved outputs support visual comparison and CLIP evaluation.

- [Lab notebook](lab4.ipynb): experiments, saved outputs, and analysis.
- [Reflection](reflection.md): guidance, structural control, interpolation limits, and deployment choices.
- [Homework](homework/README.md): prompt exploration, character styles, and configuration evaluation.

## ControlNet Comparison

![No control, scale 0.5, and scale 1.0](images/controlnet_comparison.png)

With a fixed prompt and seed, conditioning strengthens the reference silhouette and reduces appearance variation; scale 0.5 is the visual choice for this lab example.

CFG 7.5 gives the preferred macro composition; CFG 1.5 has the highest CLIP score. Part 3 did not achieve coherent interpolation or clean smile editing. Distorted endpoint reconstructions limit conclusions about latent geometry and the associated CLIP scores.

The Android character drawing is by Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), from [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Android_robot.png); preprocessing composites it onto white, resizes it, and extracts Canny edges.
