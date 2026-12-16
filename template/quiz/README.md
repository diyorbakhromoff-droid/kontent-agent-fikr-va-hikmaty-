# Islomiy test (quiz) montaji — metal uslub

Reel papkasida kerak: `voice.txt` (ovozlashtirish matni), `quiz.json` (banner, hook elementlari, savollar: cat, q, opts, ok, x, src).

1. Ovozsiz preview (taxminiy vaqtlar): `python3 template/quiz/quizbuild.py reels/reelNNN --fake`
2. Haqiqiy ovoz kelganda: Tarkan mp3 + creative_transcribe_audio so'z vaqtlari (json) →
   `python3 template/quiz/align.py reels/reelNNN voice.mp3 transcript.json`
   (har variantlar qatoridan keyin 3.2 s sukut qo'shadi — taymer shu yerda; audio/voice.mp3 va words.js yoziladi)
3. `cd reels/reelNNN && node render.js DUR 2` → ffmpeg (CLAUDE.md dagi buyruq, -i audio/voice.mp3).
