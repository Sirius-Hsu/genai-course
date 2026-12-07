# Background Generation Within One Second

To: Product and Engineering

Standard 1000-step DDPM cannot meet the one-second requirement under the course's stated A10G latency assumption. The lecture gives 4–10 seconds per image, equivalent to an average denoising cost of 4–10 ms per step: 1000 × 4–10 ms = 4–10 seconds. Each reverse step depends on the previous output, so placing independent replicas on two GPUs increases request capacity without halving a single request's sampling chain. Even an ideal twofold speedup would leave 2–5 seconds. Text encoding, image decoding, compositing, and delivery add time. The release therefore needs a much shorter generation path.

## Approach 1: DDIM with fewer steps

[DDIM](https://arxiv.org/abs/2010.02502) can reuse a compatible trained noise predictor and sample along a shorter timestep sequence. I would evaluate 20 and 50 steps on a text-conditioned latent diffusion checkpoint at 512×512. Using the course's per-step assumption, denoising would cost 0.08–0.50 seconds. Adding an explicit 0.25-second engineering allowance for encoding, decoding, compositing, and delivery produces an expected 0.33–0.75-second request. I would reserve another 0.15 seconds for scheduling variation, giving a planning range of 0.48–0.90 seconds.

The quality cost is potentially weaker texture and less reliable prompt adherence at small step counts. The FID delta on the target background distribution is unknown. We would compare the shortened sampler against its longer-step baseline using the same prompts, seeds, reference set, and sample count. I estimate 24–40 engineering hours for scheduler integration, timing instrumentation, and the initial quality comparison. The method avoids training a new model and fits the delivery window. Its main uncertainty is the minimum step count that still satisfies FID below 30.

## Approach 2: A pretrained SDXL Turbo model

[SDXL Turbo](https://huggingface.co/stabilityai/sdxl-turbo) uses adversarial diffusion distillation and supports one to four steps, including 512×512 generation with classifier-free guidance disabled. I would begin with one step and evaluate a second step when the latency budget permits. My provisional A10G request budget is 0.40–0.65 seconds for model inference and 0.15–0.25 seconds for application overhead, giving 0.55–0.90 seconds overall. These are engineering estimates. Stability AI's [reported 207 ms result](https://stability.ai/news-updates/stability-ai-sdxl-turbo) uses an A100.

Distillation can change texture, composition, and coverage of unusual prompts. A numerical FID penalty for our background distribution is unavailable. I estimate 32–48 engineering hours for model integration, one-step and two-step comparisons, and deployment profiling. This estimate covers an existing model; training a new distillation system would require a separate scope.

## Recommendation and delivery

Use SDXL Turbo as the primary approach because its training targets very short inference, leaving more room for application overhead. Keep DDIM as the fallback if Turbo misses the domain quality threshold and a compatible checkpoint meets both requirements with fewer steps. Run one resident model replica per A10G to serve concurrent requests. The one-second commitment must include queueing at an explicitly tested traffic level.

During week one, establish the reference background set and profile both candidates. Use weeks two and three for integration and quality evaluation, week four for load testing, and weeks five and six for product trials and release fixes. Require FID below 30 on the target distribution and a measured request latency below one second at the agreed load before launch.

One product risk is a visually plausible background that misses a requested object or style. FID alone cannot identify every prompt mismatch. Show the generated background as an editable preview with an explicit Accept action and a Regenerate control. Keep the user's current composition visible until acceptance, so a poor suggestion never silently replaces their work.
