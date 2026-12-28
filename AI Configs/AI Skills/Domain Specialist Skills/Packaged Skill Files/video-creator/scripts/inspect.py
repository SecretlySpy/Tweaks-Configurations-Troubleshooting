"""Inspect a trusted local export. Requires ffprobe."""
import sys,json,subprocess,pathlib
p=pathlib.Path(sys.argv[1]).resolve(strict=True)
if not p.is_file():sys.exit('Expected a local file')
data=json.loads(subprocess.check_output(['ffprobe','-v','error','-protocol_whitelist','file','-count_frames','-show_entries','stream=codec_type,codec_name,width,height,nb_read_frames,avg_frame_rate,color_space,channels,duration','-of','json',str(p)]))
if not any(s['codec_type']=='video' for s in data['streams']):sys.exit('Missing video')
print(json.dumps(data,indent=2))
