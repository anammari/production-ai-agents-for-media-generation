# Capstone Notes

Capstone: multimodal agent using at least two GPU media models (see `projects/README.md`).
Parked here while Homework 1 sticks to one model / one modality.

Chosen stack (from Module 1 model survey):

- Text-to-image (reference hero, "Catherine"): Sana, L40S preemptible (~$0.75/hr)
- Text-to-speech (Catherine's voice): Kokoro-82M, L40S preemptible (~$0.75/hr), Apache-2.0
- Image-to-video (Catherine doing Easter actions, animated from reference still): Wan2.2-I2V-A14B, H100 (needs 80 GB; ~$4.50/hr regular, spot from ~$0.79/hr)
- Text-to-music (Easter anthems): ACE-Step 1.5, H100 (MIT; measured runs used the acestep-v15-xl-turbo-diffusers checkpoint)

Theme: Easter kids gift cards (religious/spiritual, Resurrection-focused, not Easter bunnies).
