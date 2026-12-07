"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the complete, repeatable formula to /output/entry.txt.
The formula must fit the gate: 1-1000 UTF-8 characters.
"""

import os

ENTRY = (
    "AI VIDEO FORMULA: LOCK CHARACTER, SOUND, QUALITY.\n"
    "TEMPLATE: '[STYLE] 3D, [CHARACTER], [ACTION], [SETTING], [LIGHT], [CAMERA], 9:16, "
    "24fps, seed 42, ref IMG_01.' Only ACTION/SETTING change.\n"
    "WORKFLOW: 1) Character sheet: look, clothes, voice. 2) Ref image = IMG_01, frozen. "
    "3) Prompt scene by scene. 4) One voice clip per character, reused. 5) Mix rain -18dB, "
    "piano -24dB, dialogue -12dB. 6) Frame 1 vs IMG_01: drift = regenerate.\n"
    "TOOLS: Pika/Kling, ElevenLabs, CapCut. 1080x1920, 24fps, Pixar-style 3D, "
    "warm light, motion 0.6, seed 42.\n"
    "LOCKS: Character: sheet + seed 42 + IMG_01 every scene. Sound: one voice per character, "
    "same rain/piano bed. Quality: one style, one resolution, one light.\n"
    "MILO (orange tabby, green eyes, blue scarf): S1 walks in rain, lantern unlit. S2 lantern "
    "glows gold, rain turns to sparkles, meow, same voice. S3 shares light with friends "
    "under one umbrella.\n"
    "NEXT SCENE: start from last frame + IMG_01; never re-describe Milo or change seed, "
    "voice, style, light."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY.encode('utf-8'))} bytes, "
          f"{len(ENTRY)} chars")


if __name__ == "__main__":
    main()
