
import os
import subprocess
import roop.globals
import roop.utilities as util

from typing import List, Any

def run_ffmpeg(args: List[str]) -> bool:
    commands = ['ffmpeg', '-hide_banner', '-hwaccel', 'auto', '-y', '-loglevel', roop.globals.log_level]
    commands.extend(args)
    print (" ".join(commands))
    try:
        subprocess.check_output(commands, stderr=subprocess.STDOUT)
        return True
    except Exception as e:
        print(e)
    return False



def cut_video(original_video: str, cut_video: str, start_frame: int, end_frame: int) -> bool:
    fps = util.detect_fps(original_video)
    start_time = start_frame / fps
    num_frames = end_frame - start_frame

    return run_ffmpeg(['-ss',  str(start_time), '-i', original_video, '-c:v', roop.globals.video_encoder, '-c:a', 'aac', '-frames:v', str(num_frames), cut_video])

def join_videos(videos: List[str], dest_filename: str, simple: bool) -> bool:
    if simple:
        # the list file goes where the app keeps its temp files, the temp folder inside the repo doesn't exist with 'Use OS temp folder'
        txtfilename = os.path.join(os.environ["TEMP"], 'joinvids.txt')
        with open(txtfilename, "w", encoding="utf-8") as f:
            for v in videos:
                 v = v.replace('\\', '/')
                 # in quotes, or ffmpeg cuts the name off at the first space
                 v = v.replace("'", "'\\''")
                 f.write(f"file '{v}'\n")
        commands = ['-f', 'concat', '-safe', '0', '-i', f'{txtfilename}', '-vcodec', 'copy', f'{dest_filename}']
        return run_ffmpeg(commands)

    # sound is joined as well when every video has some, else only the pictures can be joined
    if join_videos_reencoded(videos, dest_filename, True):
        return True
    print('Joining with sound failed, joining the videos without sound')
    return join_videos_reencoded(videos, dest_filename, False)


def join_videos_reencoded(videos: List[str], dest_filename: str, with_audio: bool) -> bool:
    # Every file name and every option is an argument of its own. ffmpeg gets them without a shell in
    # between, which would have split one long string and taken away the quotes
    commands = []
    filter = ''
    for i,v in enumerate(videos):
        commands.extend(['-i', v])
        filter += f'[{i}:v:0][{i}:a:0]' if with_audio else f'[{i}:v:0]'
    if with_audio:
        commands.extend(['-filter_complex', f'{filter}concat=n={len(videos)}:v=1:a=1[outv][outa]', '-map', '[outv]', '-map', '[outa]'])
    else:
        commands.extend(['-filter_complex', f'{filter}concat=n={len(videos)}:v=1:a=0[outv]', '-map', '[outv]'])
    commands.append(dest_filename)
    return run_ffmpeg(commands)



def extract_frames(target_path : str, trim_frame_start, trim_frame_end, fps : float) -> bool:
    util.create_temp(target_path)
    temp_directory_path = util.get_temp_directory_path(target_path)
    commands = ['-i', target_path, '-q:v', '1', '-pix_fmt', 'rgb24', ]
    if trim_frame_start is not None and trim_frame_end is not None:
        commands.extend([ '-vf', 'trim=start_frame=' + str(trim_frame_start) + ':end_frame=' + str(trim_frame_end) + ',fps=' + str(fps) ])
    commands.extend(get_keep_all_frames_option())
    commands.append(os.path.join(temp_directory_path, '%06d.' + roop.globals.CFG.output_image_format))
    return run_ffmpeg(commands)


keep_all_frames_option = None

def get_keep_all_frames_option() -> List[str]:
    """The option that makes ffmpeg write every frame of a video as it is, without dropping or doubling any.

    Up to ffmpeg 5.0 this is '-vsync 0'. ffmpeg 5.1 brought '-fps_mode passthrough' for it and newer
    versions don't know -vsync anymore (ffmpeg 9: "Unrecognized option 'vsync'"). ffmpeg's own help
    says which one the installed version has.
    """
    global keep_all_frames_option

    if keep_all_frames_option is None:
        try:
            options = subprocess.check_output(['ffmpeg', '-hide_banner', '-h', 'long'], stderr=subprocess.STDOUT).decode(errors='ignore')
        except Exception:
            # no ffmpeg found, the call this option is for will say so. Asked again next time
            return ['-fps_mode', 'passthrough']
        keep_all_frames_option = ['-fps_mode', 'passthrough'] if '-fps_mode' in options else ['-vsync', '0']
    return keep_all_frames_option


def create_video(target_path: str, dest_filename: str, fps: float = 24.0, temp_directory_path: str = None) -> None:
    if temp_directory_path is None:
        temp_directory_path = util.get_temp_directory_path(target_path)
    run_ffmpeg(['-r', str(fps), '-i', os.path.join(temp_directory_path, f'%06d.{roop.globals.CFG.output_image_format}'), '-c:v', roop.globals.video_encoder, '-crf', str(roop.globals.video_quality), '-pix_fmt', 'yuv420p', '-vf', 'colorspace=bt709:iall=bt601-6-625:fast=1', '-y', dest_filename])
    return dest_filename


def create_gif_from_video(video_path: str, gif_path):
    from roop.capturer import get_video_frame

    fps = util.detect_fps(video_path)
    frame = get_video_frame(video_path)

    run_ffmpeg(['-i', video_path, '-vf', f'fps={fps},scale={frame.shape[0]}:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse', '-loop', '0', gif_path])


def restore_audio(intermediate_video: str, original_video: str, trim_frame_start, trim_frame_end, final_video : str) -> None:
	fps = util.detect_fps(original_video)
	commands = [ '-i', intermediate_video ]
	if trim_frame_start is None and trim_frame_end is None:
		commands.extend([ '-c:a', 'copy' ])
	else:
		# if trim_frame_start is not None:
		# 	start_time = trim_frame_start / fps
		# 	commands.extend([ '-ss', format(start_time, ".2f")])
		# else:
		# 	commands.extend([ '-ss', '0' ])
		# if trim_frame_end is not None:
		# 	end_time = trim_frame_end / fps
		# 	commands.extend([ '-to', format(end_time, ".2f")])
		# commands.extend([ '-c:a', 'aac' ])
		if trim_frame_start is not None:
			start_time = trim_frame_start / fps
			commands.extend([ '-ss', format(start_time, ".2f")])
		else:
			commands.extend([ '-ss', '0' ])
		if trim_frame_end is not None:
			end_time = trim_frame_end / fps
			commands.extend([ '-to', format(end_time, ".2f")])
		commands.extend([ '-i', original_video, "-c",  "copy" ])

	commands.extend([ '-map', '0:v:0', '-map', '1:a:0?', '-shortest', final_video ])
	run_ffmpeg(commands)
