#!/usr/bin/env python3
"""Lock the Character, Lock the Look: one reusable AI-video formula (997 chars)."""
import os

ENTRY = """LOCK SABLE [swap brackets]
1 SHEET:Sable,9,3.5-head;amber eyes,gap tooth,left chin scar;ink bob+teal streak;mustard coat#E8A812,red boots,brass lantern.Front/side/back/3-4+smile/frown/surprise;best=REF.
2 LOCK:seed4217;REF=IP-Adapter.85(LoRA.8),CFG6,denoise.35.Anchor:'Sable:amber eyes,gap tooth,teal streak,mustard coat,red boots,lantern,flat2D storybook,ink outline.'
3 SHOT:'[anchor]+[action]+[place/time]+[35mm wide/50mm CU,slow push]+[lantern key,dusk fill].Neg:extra fingers,outfit/hair change,photoreal,text,morphing prop.'4-6s;last frame=next first;cut on action;keep eyeline/wardrobe/props/bg.
4 VOICE:one TTS/clone:girl9,+2st,150wpm,-16LUFS.Lines first,<=12 words,.4s pauses;lip-sync to track(M/B/P closed),never regen.Room-38dB,music-24dB duck6 under speech,SFX on hits.
5 FINISH:720p>upscale1080p,24fps interp,deflicker.QC vs REF:scar,streak,coat,lantern hand;fail=regen,denoise down.H264 CRF18,AAC192k.
FIX drift>ref.9/less motion;flicker>deflicker;lips>shorten/re-time;muddy>relight."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
