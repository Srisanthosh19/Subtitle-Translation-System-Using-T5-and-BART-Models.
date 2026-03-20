import subprocess

class AudioVideoMergeModel:
    def merge_audio_with_video(self, video, audio, output):

        cmd = [
            "ffmpeg",
            "-i", video,
            "-i", audio,
            "-c:v", "copy",
            "-c:a", "aac",
            output
        ]

        subprocess.run(cmd, check=True)