#!/usr/bin/env python3
"""Lock the Character, Lock the Look v2: reusable AI-video formula, 999 chars."""
import os

ENTRY = """SABLE LOCK [swap 1 only]
1 SHEET:Sable,9,3.5-head;amber eyes,gap tooth,chin scar L;ink bob+teal streak;mustard coat#E8A812,red boots,lantern.4 views+smile/frown/surprise;=REF.
2 LOCK:seed4217;REF=IP-Adapter.85(or LoRA.8),CFG6,denoise.35.Verbatim:'Sable,amber eyes,gap tooth,teal streak,mustard coat,red boots,lantern,flat2D,ink outline.'Fix wardrobe/props/bg plate.
3 SHOT 4-6s:[anchor]+[face/action]+[place/time]+[35mm wide/50mm CU]+[lantern key,dusk fill]+[style:flat2D].Neg:extra fingers,hair/outfit change,photoreal,text,morphing props.Last frame=next first;cut on action,match eyeline.
4 VOICE FIRST:one TTS/clone(girl9,+2st,150wpm,-16LUFS)all lines first;max12 words,.4s pauses;lip-sync to track(M/B/P shut),no re-voice.Room-38dB,music-24dB duck6,SFX on hits.
5 FINISH:720p>upscale1080p,interp24fps,deflicker,inpaint hands.QC vs REF:scar side,streak,coat,lantern hand;fail=regen,denoise down.H264 CRF18,AAC.
FIX drift:ref.9,less motion;flicker:deflicker;lips:re-time;muddy:relight,no recolour."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
