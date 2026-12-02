"""Generate Day 17 dashcam images with SD 1.5. One-off lab script."""
import os
from pathlib import Path

import torch
from diffusers import StableDiffusionPipeline

out = Path("ai_images")
out.mkdir(exist_ok=True)

negative = (
    "cartoon, illustration, painting, watermark, logo, extra limbs, extra fingers, "
    "distorted face, deformed body, warped wheels, duplicate people, text, blurry, lowres"
)

# 5 groups x 5 kept targets. Seeds chosen up front; bad frames are deleted after review.
jobs = []
g1 = [
    (172901, "dashcam photo, Vietnamese residential street, morning, one parked city bus at the curb, a small child stepping out from behind the bus, natural proportions, documentary"),
    (172903, "dashcam photo, Vietnamese town street, late afternoon sun, parked white bus, child emerging from behind the front of the bus, realistic, road safety dataset"),
    (172909, "dashcam photo, Vietnamese residential road, overcast, parked bus, child half hidden behind the bus then stepping into the lane, photorealistic"),
    (172919, "dashcam photo, Vietnam neighborhood, soft daylight, city bus stopped, little child walking out from behind the rear of the bus, cars parked, realistic"),
    (172927, "dashcam photo, Vietnamese street after light rain, parked bus, child stepping from behind the bus toward the camera car, wet asphalt, documentary"),
]
g2 = [
    (172933, "dashcam photo, Hanoi street at night, heavy rain, pedestrian crossing the road, wet road reflections, bus and cars, photorealistic"),
    (172941, "dashcam photo, Hanoi old quarter at night, pouring rain, person with umbrella crossing, motorbikes parked, shiny asphalt, realistic"),
    (172947, "dashcam photo, Vietnamese city night, heavy rain streaks, pedestrian on a zebra crossing, headlights, wet reflections, documentary"),
    (172953, "dashcam photo, Hanoi street night rain, two pedestrians crossing in front of a bus, flooded reflections, dark sky, realistic"),
    (172961, "dashcam photo, night rain in Hanoi, person running across the street, cars waiting, strong wet-road reflections, dashcam, photorealistic"),
]
g3 = [
    (172969, "dashcam photo, narrow Vietnamese alley, daytime, parked cars both sides, people walking, balconies overhead, realistic"),
    (172973, "dashcam photo, tight Hanoi alley in daylight, scooters and a car parked, two pedestrians walking toward camera, natural light"),
    (172979, "dashcam photo, narrow Vietnam residential lane, noon, parked cars, person carrying a bag, sunlight and shadow, documentary"),
    (172983, "dashcam photo, very narrow Vietnamese alley, daytime, cars parked close, several people walking, overhead wires, photorealistic"),
    (172989, "dashcam photo, small Vietnamese street between houses, daytime, parked van and cars, pedestrians on the roadway, realistic dashcam"),
]
g4 = [
    (173003, "dashcam photo, Vietnamese road in dense fog, bus and cars ahead, a person standing on the roadside, low contrast, photorealistic"),
    (173009, "dashcam photo, foggy morning Vietnam highway edge, bus barely visible ahead, pedestrian on the shoulder, gray mist, documentary"),
    (173013, "dashcam photo, Vietnamese street strong backlight, sun in front, silhouettes of a bus, cars and a person crossing, lens flare, realistic"),
    (173021, "dashcam photo, Vietnam road at sunrise, heavy backlight, oncoming cars, a person on the roadside, hazy glow, dashcam"),
    (173027, "dashcam photo, dense fog on a Vietnamese urban road, car brake lights ahead, bus shape in mist, pedestrian near the curb, realistic"),
]
g5 = [
    (173033, "dashcam photo, crowded Vietnamese city street at rush hour, buses, cars, many pedestrians, late afternoon, photorealistic"),
    (173039, "dashcam photo, Hanoi rush hour, packed street, bus in the lane, cars bumper to bumper, people crossing between vehicles, realistic"),
    (173047, "dashcam photo, Saigon street at rush hour, dense traffic, bus, cars, pedestrians on the crosswalk, warm evening light, documentary"),
    (173051, "dashcam photo, crowded Vietnam intersection, rush hour, several buses and cars, many people waiting and walking, realistic dashcam"),
    (173057, "dashcam photo, busy Vietnamese boulevard at dusk rush hour, bus, cars, motorbike crowd kept small, pedestrians crossing, photorealistic"),
]
for group, prompts in (("g1", g1), ("g2", g2), ("g3", g3), ("g4", g4), ("g5", g5)):
    for i, (seed, prompt) in enumerate(prompts, start=1):
        jobs.append((f"{group}_{i:02d}.png", seed, prompt))

pipe = StableDiffusionPipeline.from_pretrained(
    "stable-diffusion-v1-5/stable-diffusion-v1-5",
    torch_dtype=torch.float16,
    variant="fp16",
    use_safetensors=True,
    safety_checker=None,
    requires_safety_checker=False,
)
pipe = pipe.to("cuda")
pipe.enable_attention_slicing()
try:
    pipe.vae.enable_slicing()
except Exception:
    pass

log = out / "_prompts.txt"
lines = ["model: stable-diffusion-v1-5/stable-diffusion-v1-5", "dtype: fp16", "size: 768x432", "steps: 28", "guidance: 7.5", f"negative: {negative}", ""]
for name, seed, prompt in jobs:
    dest = out / name
    print("GEN", name, flush=True)
    image = pipe(
        prompt,
        negative_prompt=negative,
        width=768,
        height=432,
        num_inference_steps=28,
        guidance_scale=7.5,
        generator=torch.Generator(device="cuda").manual_seed(seed),
    ).images[0]
    image.save(dest)
    lines.append(f"{name}\tseed={seed}\t{prompt}")
    log.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("done", len(jobs))
