import os
import tempfile
import streamlit as st
from moviepy.editor import VideoFileClip

from modules.transcription import TranscriptionModel
from modules.translation import TranslationModel
from modules.refinement import RefinementModel
from modules.video_process import VideoProcessingModel
from modules.audio_video_merge import AudioVideoMergeModel

st.title("🎥 Subtitle Translation Tool")

uploaded_file = st.file_uploader("Upload a video", type=["mp4"])

languages = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Hindi": "hi"
}

selected_language = st.selectbox("Select Target Language", list(languages.keys()))
target_language = languages[selected_language]

if st.button("Process Video") and uploaded_file:

    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as temp_video:
        temp_video.write(uploaded_file.read())
        video_path = temp_video.name

    st.info("Processing... Please wait ⏳")

    transcription_model = TranscriptionModel()
    translation_model = TranslationModel()
    refinement_model = RefinementModel()
    video_processor = VideoProcessingModel()
    merger = AudioVideoMergeModel()

    try:
        video_clip = VideoFileClip(video_path)
        audio_path = tempfile.NamedTemporaryFile(delete=False, suffix=".aac").name
        video_clip.audio.write_audiofile(audio_path)

        segments = transcription_model.transcribe_audio(audio_path)

        subtitles = []
        for segment in segments:
            translated = translation_model.translate(segment["text"], target_language)
            refined = refinement_model.refine_text(translated)

            subtitles.append({
                "start": segment["start"],
                "end": segment["end"],
                "refined": refined
            })

        subtitled_video = video_processor.add_subtitles_to_video(video_path, subtitles)

        final_output = os.path.join(tempfile.gettempdir(), "final_video.mp4")
        merger.merge_audio_with_video(subtitled_video, audio_path, final_output)

        st.success("Done ✅")

        with open(final_output, "rb") as f:
            st.download_button("Download Video", f, file_name="output.mp4")

    except Exception as e:
        st.error(f"Error: {e}")