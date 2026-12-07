# Lab 2 Reflection

## Q1. A 200 ms generation budget

The stated four second SDXL baseline needs more than a twentyfold speedup to finish below 200 ms. I would examine fewer sampling steps with DDIM or another efficient solver; a distilled model; a smaller denoiser; lower resolution; and a compact latent representation. Fewer steps can weaken detail, smaller models can lose capacity, and lower resolution limits the final image. Distillation also changes the model's quality profile. Runtime options include reduced precision, quantization, compiled kernels, efficient attention, and keeping model weights resident on the GPU. Quantization needs quality evaluation, and compilation adds setup work. A faster GPU can reduce latency; multiple replicas mainly improve capacity. Batching improves throughput and can increase an individual user's wait.

Caching helps repeated requests. Reusing intermediate features can accelerate nearby edits and needs checks for stale content. Progressive previews improve responsiveness, with final completion measured separately. I would first evaluate an existing [SDXL Turbo checkpoint](https://huggingface.co/stabilityai/sdxl-turbo) at one step. Its training directly supports very short inference. I would measure the complete request on the deployment GPU, including text encoding, decoding, and delivery.

## Q2. Interpreting the schedule comparison

In the question's example, FID values of 28 for cosine and 35 for linear support cosine for that particular evaluation, with the comparison depending on the dataset, training budget, architecture, sampler, generated sample count, and random seeds; one pair of scores cannot establish how either schedule will perform across other datasets or deployment settings, especially when those conditions change together.

A linear schedule could be preferable for a simple digit dataset under a short training budget if repeated runs show that it reaches the required visual quality and FID sooner, or for an existing checkpoint trained with that schedule, whose noise levels must remain aligned with the denoiser during inference; this decision should follow the actual task and measured resource cost.

To assess the claim, I would keep the architecture, initialization, optimizer, training duration, evaluation images, and sampling method comparable, repeat training with several seeds, and inspect both the FID variation and the generated images; the resulting evidence would support a recommendation for those tested conditions and identify whether the observed seven point gap persists under ordinary experimental variation.

## Q3. Removing U-Net skip connections

I would expect weaker edges and less precise local structure after removing the encoder-to-decoder skip connections. Downsampling compresses spatial information: nearby pixels become represented by a smaller feature map, and some fine distinctions disappear. The bottleneck can describe broad shape and location. Reconstructing a narrow stroke or a clothing boundary from that compressed representation becomes harder.

Skip connections give each decoder level access to encoder features at a matching resolution. These features preserve local positions and texture cues from the noisy input. The decoder combines them with broader context and the time embedding to estimate the noise that should be removed. This is useful near the end of sampling, when subtle corrections determine whether an edge looks clean. The network learns how to use these features at different noise levels; copying noisy pixels directly would not solve the denoising task.

Removing these paths also changes gradient flow and can make optimization harder. I would expect the model to retain some recognizable global shapes and lose detail first.

## Q4. Making regeneration produce a new image

With eta set to zero, DDIM introduces no fresh random noise during its reverse updates. The starting noise, model parameters, prompt, and selected timesteps determine the complete trajectory. Reusing all four inputs therefore reproduces the same image under the same deterministic numerical execution. Resetting the random seed before every click is a common way to create this behavior accidentally. Determinism is useful for comparing prompts or samplers because it holds the initial random input fixed.

My first fix would draw a fresh starting noise tensor for each regeneration request and keep eta at zero. The interface could store the seed with each accepted image so users can reproduce an earlier result. Drawing a new tensor adds little work and leaves the number of denoiser evaluations unchanged.

My second fix would use a small positive eta and fresh random draws in the DDIM update. This adds controlled randomness along the trajectory, including when the initial noise is reused. I would keep the same short sampling schedule and evaluate the resulting quality and variation. Both fixes preserve the main speed benefit of using fewer denoising steps; they change where randomness enters the generation process.
