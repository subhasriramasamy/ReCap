class SubtitleGenerator:

    def __init__(self, output_path="output/subtitles.srt"):
        self.output_path = output_path

    def format_timestamp(self, seconds):
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        seconds_remaining = seconds % 60

        milliseconds = int((seconds_remaining - int(seconds_remaining)) * 1000)

        return (
            f"{hours:02d}:"
            f"{minutes:02d}:"
            f"{int(seconds_remaining):02d},"
            f"{milliseconds:03d}"
        )

    def generate(self, transcript):

        with open(
            self.output_path,
            "w",
            encoding="utf-8"
        ) as file:

            for index, segment in enumerate(transcript, start=1):

                start = self.format_timestamp(segment["start"])
                end = self.format_timestamp(segment["end"])

                file.write(f"{index}\n")
                file.write(f"{start} --> {end}\n")
                file.write(f"{segment['text']}\n")
                file.write("\n")

        return self.output_path