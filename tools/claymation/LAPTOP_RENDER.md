# Render the Kordovan brand film on your laptop (about 720 frames)
Why: the cloud container restarts about hourly and kills the render. A laptop with Blender does not.

## Steps (Windows or Mac)
1. Get the latest scripts: in your KDV folder run `git fetch origin claude/hopeful-mccarthy-grntwn` then `git checkout claude/hopeful-mccarthy-grntwn` then `git pull`.
2. Make sure Blender 4.x or 5.x is installed (any recent version works).
3. In a terminal, from the KDV folder:
   `python tools/claymation/render_local.py`
   (If it says Blender not found: `python tools/claymation/render_local.py --blender "C:\Program Files\Blender Foundation\Blender 5.0\blender.exe"`)
4. It is resumable: if it stops, run the same command again and it continues from the missing frames. Frames land in `tools/claymation/film_frames/<shot>/`.
5. When it says ALL DONE, install ffmpeg and pillow (`pip install pillow`; ffmpeg from ffmpeg.org or `winget install ffmpeg` / `brew install ffmpeg`), then:
   `python tools/claymation/assemble_film.py tools/claymation/film_frames kordovan_film.mp4`
   The narration (Hyperion), the CC0 piano nocturne and the end card are already in the repo (`ops/marketing/video/film_assets/`).
6. Send me kordovan_film.mp4 (or open Claude Code on the laptop and ask it to run steps 3 and 5).

## Notes
- It uses the GPU automatically if Blender can (NVIDIA RTX or Apple chip). On a CPU-only laptop it is about as slow as the cloud.
- Output is a draft for the Founder's approval. Nothing is posted.
- Render settings: 854x480, 20 samples. Pass `--res 1280 720 --samples 32` for sharper (slower).
