# libraries
import streamlit as st
import streamlit_webrtc as st_rtc
import os

#helpers
import callbacks
import consts
from factory import QueueFactory
from google import genai

client = genai.Client(
    http_options={"api_version": "v1beta"},
    api_key=os.getenv(consts.API_KEY_VARNAME)
)

CONFIG = {"response_modalities": ["TEXT"]}

# Streamlit WebRTC streamer with custom processors
def main():
    # TODO: Start a background process to consume from audio/video queues and post to gemini API.

    # WebRTC module to start a video stream from camera.
    streamer = st_rtc.webrtc_streamer(
        key="sample",
        queued_video_frames_callback=callbacks.queued_video_frames_callback,
        queued_audio_frames_callback=callbacks.queued_audio_frames_callback
    )

    if not streamer.state.playing:
        st.json({
            "AUDIO_FRAMES_CAPTURED": QueueFactory.AUDIO_FRAMES_CAPTURED,
            "VIDEO_FRAMES_CAPTURED": QueueFactory.VIDEO_FRAMES_CAPTURED
        })


if __name__ == "__main__":
    main()
