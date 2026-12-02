"""Fetch Day 17 dashcam images. Pollinations Flux, because local SD weights did not download."""
import urllib.parse
import urllib.request
from io import BytesIO
from pathlib import Path

from PIL import Image

out = Path("ai_images")
out.mkdir(exist_ok=True)

# 5 groups x 6 candidates. Keep the usable ones after visual review.
jobs = {
    "g1": [
        (172901, "dashcam photo, Vietnamese residential street, morning, one parked city bus at the curb, a small child stepping out from behind the bus, natural proportions, documentary, photorealistic"),
        (172903, "dashcam photo, Vietnamese town street, late afternoon sun, parked white bus, child emerging from behind the front of the bus, realistic road, documentary"),
        (172909, "dashcam photo, Vietnamese residential road, overcast, parked bus, child half hidden behind the bus stepping into the lane, photorealistic"),
        (172919, "dashcam photo, Vietnam neighborhood, soft daylight, city bus stopped, little child walking out from behind the rear of the bus, cars parked, realistic"),
        (172927, "dashcam photo, Vietnamese street after light rain, parked bus, child stepping from behind the bus toward the camera car, wet asphalt, documentary"),
        (172929, "dashcam photo, quiet Vietnamese residential street, daytime, yellow bus parked, one child peeking out from behind the bus, realistic proportions"),
    ],
    "g2": [
        (172933, "dashcam photo, Hanoi street at night, heavy rain, pedestrian crossing the road, wet road reflections, bus and cars, photorealistic"),
        (172941, "dashcam photo, Hanoi old quarter at night, pouring rain, person crossing, shiny asphalt, headlights, realistic"),
        (172947, "dashcam photo, Vietnamese city night, heavy rain streaks, pedestrian on a zebra crossing, headlights, wet reflections, documentary"),
        (172953, "dashcam photo, Hanoi street night rain, two pedestrians crossing in front of a bus, flooded reflections, dark sky, realistic"),
        (172961, "dashcam photo, night rain in Hanoi, person running across the street, cars waiting, strong wet-road reflections, dashcam, photorealistic"),
        (172963, "dashcam photo, rainy night Vietnamese avenue, pedestrian with umbrella crossing, bus ahead, wet road mirror, realistic"),
    ],
    "g3": [
        (172969, "dashcam photo, narrow Vietnamese alley, daytime, parked cars both sides, people walking, balconies overhead, realistic"),
        (172973, "dashcam photo, tight Hanoi alley in daylight, a car parked, two pedestrians walking toward camera, natural light"),
        (172979, "dashcam photo, narrow Vietnam residential lane, noon, parked cars, person carrying a bag, sunlight and shadow, documentary"),
        (172983, "dashcam photo, very narrow Vietnamese alley, daytime, cars parked close, several people walking, overhead wires, photorealistic"),
        (172989, "dashcam photo, small Vietnamese street between houses, daytime, parked van and cars, pedestrians on the roadway, realistic dashcam"),
        (172991, "dashcam photo, narrow daytime lane in Vietnam, houses close on both sides, parked car, two people walking, documentary"),
    ],
    "g4": [
        (173003, "dashcam photo, Vietnamese road in dense fog, bus and cars ahead, a person standing on the roadside, low contrast, photorealistic"),
        (173009, "dashcam photo, foggy morning Vietnam road, bus barely visible ahead, pedestrian on the shoulder, gray mist, documentary"),
        (173013, "dashcam photo, Vietnamese street strong backlight, sun in front, silhouettes of a bus, cars and a person crossing, lens flare, realistic"),
        (173021, "dashcam photo, Vietnam road at sunrise, heavy backlight, oncoming cars, a person on the roadside, hazy glow, dashcam"),
        (173027, "dashcam photo, dense fog on a Vietnamese urban road, car brake lights ahead, bus shape in mist, pedestrian near the curb, realistic"),
        (173029, "dashcam photo, Vietnamese highway in thick fog, bus ahead, car taillights, one person on the shoulder, photorealistic"),
    ],
    "g5": [
        (173033, "dashcam photo, crowded Vietnamese city street at rush hour, buses, cars, many pedestrians, late afternoon, photorealistic"),
        (173039, "dashcam photo, Hanoi rush hour, packed street, bus in the lane, cars close together, people crossing between vehicles, realistic"),
        (173047, "dashcam photo, Saigon street at rush hour, dense traffic, bus, cars, pedestrians on the crosswalk, warm evening light, documentary"),
        (173051, "dashcam photo, crowded Vietnam intersection, rush hour, several buses and cars, many people waiting and walking, realistic dashcam"),
        (173057, "dashcam photo, busy Vietnamese boulevard at dusk rush hour, bus, cars, pedestrians crossing, photorealistic"),
        (173059, "dashcam photo, packed Vietnamese city road at rush hour, bus and cars ahead, pedestrians on both sidewalks and the crossing, realistic"),
    ],
}

def fetch(name, seed, prompt):
    dest = out / name
    if dest.exists() and dest.stat().st_size > 10000:
        raw = dest.read_bytes()[:8]
        if raw.startswith(b"\x89PNG"):
            print("SKIP", name, flush=True)
            return
    query = urllib.parse.urlencode({
        "width": 768,
        "height": 432,
        "seed": seed,
        "model": "flux",
        "nologo": "true",
        "enhance": "false",
        "nofeed": "true",
    })
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt) + "?" + query
    req = urllib.request.Request(url, headers={"User-Agent": "day17-lab/1.0"})
    print("GET", name, flush=True)
    with urllib.request.urlopen(req, timeout=180) as response:
        data = response.read()
        kind = response.headers.get("content-type", "")
    if not data.startswith(b"\x89PNG") and not data.startswith(b"\xff\xd8"):
        raise SystemExit(f"{name}: not an image ({kind}, {len(data)} bytes, {data[:80]!r})")
    image = Image.open(BytesIO(data)).convert("RGB")
    if image.size != (768, 432):
        image = image.resize((768, 432), Image.Resampling.LANCZOS)
    image.save(dest, format="PNG")
    print("OK", name, image.size, kind, flush=True)


if __name__ == "__main__":
    import sys
    only = sys.argv[1:] 
    lines = [
        "tool: Pollinations image API",
        "model: flux",
        "size: 768x432",
        "note: local stable-diffusion-v1-5 download stalled at 0 bytes, so images were generated remotely",
        "",
    ]
    n = 0
    for group, prompts in jobs.items():
        for i, (seed, prompt) in enumerate(prompts, start=1):
            name = f"{group}_{i:02d}.png"
            if only and name not in only and group not in only:
                continue
            fetch(name, seed, prompt)
            lines.append(f"{name}\tseed={seed}\t{prompt}")
            n += 1
    tag = only[0] if len(only) == 1 else "all"
    (out / f"_prompts_{tag}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("done", n)
