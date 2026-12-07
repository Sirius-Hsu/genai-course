# Week 4 Homework: Controlled Image Generation

| Product: technical, Euler | Interior: technical, Euler | Nature: technical, DPM++ 2M |
| --- | --- | --- |
| ![Blue ceramic mug](images/p1_product_5.png) | ![Office lounge](images/p1_interior_5.png) | ![Mountain lake](images/p1_nature_3.png) |

This project generates 15 images across product photography, interiors, and landscapes using controlled prompt and scheduler comparisons. Canny ControlNet carries one character through five styles and a four-scale clay experiment. A shared five-prompt benchmark compares SDXL base, SDXL with ControlNet, and four-step SDXL Turbo.

- [Notebook](notebook.ipynb): generation pipelines, galleries, prompt analysis, deployment memo, and the complete CLIP/LPIPS/human evaluation table.
- [Evaluation report](report.md): configuration strengths and limits.
- [Images](images/): all generated images and labelled comparison grids.

Turbo has the highest mean CLIP score, 0.3590. SDXL base and Turbo tie at 3.2/5 for mean human preference; ControlNet performs best on the clay rating. The character sweep supports scale 0.8 for the tested gallery.

Part 1 filename suffixes 1–5 identify abstract/DPM++, specific/DPM++, technical/DPM++, specific/Euler, and technical/Euler. Part 2 filenames identify style or conditioning scale; Part 3 filenames identify configuration, prompt number, and style.

The Android character drawing is by Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), from [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Android_robot.png); preprocessing composites it onto white, resizes it, and extracts Canny edges.
