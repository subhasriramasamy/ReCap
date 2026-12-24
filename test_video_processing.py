from src.video_processing import VideoProcessor


video_path = "input/video.mp4"
subtitle_path = "output/tamil_subtitles.srt"
output_path = "output/recap_tamil.mp4"


processor = VideoProcessor()

result = processor.add_subtitles(
    video_path,
    subtitle_path,
    output_path
)

print("\nCaptioned video created:")
print(result)