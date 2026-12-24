import subprocess
from pathlib import Path


class VideoProcessor:

    def add_subtitles(self, video_path, subtitle_path, output_path):

        video_path = Path(video_path).resolve()
        subtitle_path = Path(subtitle_path).resolve()
        output_path = Path(output_path).resolve()

        project_root = Path(__file__).resolve().parent.parent
        font_dir = project_root / "fonts"

        output_path.parent.mkdir(parents=True, exist_ok=True)

        # FFmpeg-friendly paths
        subtitle_path_ffmpeg = str(subtitle_path).replace("\\", "/")
        subtitle_path_ffmpeg = subtitle_path_ffmpeg.replace(":", "\\:")

        font_dir_ffmpeg = str(font_dir).replace("\\", "/")
        font_dir_ffmpeg = font_dir_ffmpeg.replace(":", "\\:")

        # Subtitle styling
        subtitle_filter = (
            f"subtitles='{subtitle_path_ffmpeg}'"
            f":fontsdir='{font_dir_ffmpeg}'"
            f":force_style='"
            f"FontName=Noto Sans Tamil,"
            f"FontSize=9,"
            f"Bold=0,"
            f"PrimaryColour=&H00FFFFFF,"
            f"OutlineColour=&H00000000,"
            f"Outline=1,"
            f"Shadow=0,"
            f"Alignment=2,"
            f"MarginL=15,"
            f"MarginR=15,"
            f"MarginV=25,"
            f"WrapStyle=2"
            f"'"
        )

        command = [
            "ffmpeg",
            "-y",
            "-i", str(video_path),

            "-vf", subtitle_filter,

            "-c:v", "libx264",
            "-preset", "medium",
            "-crf", "23",

            "-c:a", "aac",
            "-b:a", "192k",

            str(output_path)
        ]

        print("\n========== ReCap Video Processing ==========")
        print("Video:", video_path)
        print("Subtitle:", subtitle_path)
        print("Font:", font_dir)
        print("============================================\n")

        subprocess.run(command, check=True)

        print("\n✓ Captioned video created successfully!")
        print("Output:", output_path)

        return output_path