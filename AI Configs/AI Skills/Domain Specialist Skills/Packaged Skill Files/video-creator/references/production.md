# Production guide
## Story, camera and cutting
For tutorials show the outcome, demonstrate each action and hold the result long enough to inspect. Mask private fields throughout motion. For interviews build a dialogue edit first, then cover cuts with relevant detail shots. For ads establish the audience problem early and support claims visually.
Use a wide shot for geography, a medium for action and close-ups for detail. Maintain eyelines and the 180-degree axis unless a reset shot reorients viewers. Match movement across cuts. Let incoming audio precede a picture change (J-cut) to anticipate a scene or carry outgoing audio over the next picture (L-cut) to preserve emotion. Cut redundant beats before accelerating speech.
Use key light direction to shape faces, fill to control contrast and separation from the background for depth. Match white balance across angles. Animate with deliberate acceleration, deceleration and settle time. For tracked graphics inspect occlusions, motion blur, perspective, edge chatter and grain.

## Select tools by task
Use Resolve or Premiere for revision-heavy timelines, Fusion or After Effects for composites, Blender for 3D and FFmpeg for repeatable transforms. Confirm actual access and codec support first. For complex sources use proxies and relink originals before final output. Keep original, working timeline, master and delivery copies distinct.
Inspect local trusted media with ffprobe -v error -show_streams -show_format -of json input.mp4
For an ordinary SDR source with one picture and optional audio, this creates a padded square preview without stretching. Check framing before approving. It omits captions and extra audio tracks.
ffmpeg -n -i input.mp4 -map 0:v:0 -map '0:a:0?' -vf 'scale=320:320:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=320:320:(ow-iw)/2:(oh-ih)/2,setsar=1' -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart preview.mp4
For vertical adaptations follow the subject with keyframes or use a composed layout where cropping loses essential detail. Avoid forcing a frame rate without checking cadence and sync.

## Finishing
Identify input transfer function and gamut before conversion. Set working and output spaces explicitly. Balance exposure using waveform, neutral tones using RGB parade and saturation using vectorscope. Match shots before adding a look. Avoid double transforms. Inspect HDR to SDR highlights and shadow separation on the target display.
Clean dialogue conservatively, use room tone under edits, lower music under speech and check mono compatibility. Measure integrated loudness and true peak against the destination brief. EBU R128 broadcast guidance uses −23 LUFS. Do not apply that target universally.
Correct names in captions, identify speakers where needed, include meaningful sounds and time captions to speech. Check line breaks, contrast, mobile overlays and key visuals. Supply transcript or description when appropriate.
Decode the export and inspect first and last frames, cut points, titles, dark shots and peak motion. Listen at beginning, middle and end for drift. Check full playback when possible. Verify duration, frame count where applicable, audio layout, color tags and requested caption format.
Use python3 scripts/check.py with normalized JSON on stdin. It compares specified fields exactly, ignores extra observations and lists mismatches. Exit 0 matches, 1 differs. Validate actual stream properties separately.
{"expected":{"width":320,"height":320,"audio":true},"observed":{"width":320,"height":180,"audio":true}}

## Primary references
- Editing, Fusion, Fairlight and scopes https://www.blackmagicdesign.com/products/davinciresolve/training
- Color transforms https://helpx.adobe.com/premiere/desktop/correct-color/set-up-color-management/how-color-management-works.html
- Animation and sequencing https://docs.blender.org/manual/en/latest/video_editing/
- Inspection https://ffmpeg.org/ffprobe.html
- Filter options https://ffmpeg.org/ffmpeg-filters.html
- Loudness https://tech.ebu.ch/publications/r128
- Accessibility https://www.w3.org/WAI/media/av/
- Verify platform settings at delivery https://support.google.com/youtube/answer/1722171
