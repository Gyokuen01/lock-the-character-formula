import os

ENTRY = """LOCK Nia, 9: round face, amber eyes, black bob, red clip left, teal hoodie, mustard shorts, white sneakers, 3.5-head body; palette teal/mustard/ink.
1 REF: one seed - front/side/back/3-4, 6 expressions, 4 poses; best upscale = REF.png. LoRA (15 crops, nia_v1) or pin REF every shot.
2 TEMPLATE: "[nia_v1+REF] Nia [action], [WS/MS/CU], [camera], [place+props], window light, flat 2D anime --seed 4217 --ar 16:9" Negative: "new face/hair/outfit, extra fingers, text, morphing".
3 CONTINUITY: seed + LoRA 0.8 locked; wardrobe/prop list per scene; last frame shot N = first-frame ref N+1; reuse background plate; check clip, hair, hoodie each cut.
4 VOICE: one TTS voice ID, pitch +2, rate 0.95, -16 LUFS, all lines one session; viseme lip-sync, blink 3-5s; ambience -30dB, music -12dB under speech.
5 QC: reject face/outfit/clip failures; deflicker, 24fps, upscale 1080p, H.264 CRF18, AAC 192k, captions.
FIX: drift -> raise LoRA/ref, cut motion; flicker -> denoise; lip drift -> re-align, shorten line."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod("/output/entry.txt", 0o644)
print(len(ENTRY))
