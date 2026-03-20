import cv2
import os
import tempfile

class VideoProcessingModel:
    def add_subtitles_to_video(self, video_path, subtitles):

        cap = cv2.VideoCapture(video_path)

        fps = int(cap.get(cv2.CAP_PROP_FPS))
        w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        output_path = os.path.join(tempfile.gettempdir(), "subtitled.mp4")

        out = cv2.VideoWriter(output_path, cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))

        frame_count = 0

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            time_sec = frame_count / fps

            for sub in subtitles:
                if sub["start"] <= time_sec <= sub["end"]:
                    cv2.putText(frame, sub["refined"], (50, h - 50),
                                cv2.FONT_HERSHEY_SIMPLEX, 1,
                                (255, 255, 255), 2)
                    break

            out.write(frame)
            frame_count += 1

        cap.release()
        out.release()

        return output_path