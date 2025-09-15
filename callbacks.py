import av
from factory import QueueFactory
from typing import List
import io
import base64
from google import genai
from google.genai import types

async def queued_video_frames_callback(frames: List[av.VideoFrame]) -> List[av.VideoFrame]:
    # Get PIL image
    # Post image with mime type to the queue.
    # Return the frame back.
    for frame in frames:
        frame_image = frame.to_image()
        frame_image.thumbnail((1024, 1024))

        image_io = io.BytesIO()
        frame_image.save(image_io, format="jpeg")
        image_io.seek(0)
        mime_type = "image/jpeg"
        image_bytes = image_io.read()
        await QueueFactory.post_video({"mime_type": mime_type, "data": base64.b64encode(image_bytes).decode()})

    return frames

async def queued_audio_frames_callback(frames: List[av.AudioFrame]) -> List[av.AudioFrame]:
    # TODO: Get the audio frames.

    for frame in frames:
        await QueueFactory.post_audio({})
    return frames

async def send_realtime_data(model:str, client: genai.Client, config):
     # TODO: Move session creation outside the async function.
     # This will enable us to have another async function to wait on response from the session.
    async with client.aio.live.connect(model=model, config=config) as session:
        # TODO: Read from DATA queue and post to gemini AI.
        # Poll every 'x' time if queue is empty.
        await session.send_realtime_input(media=types.Blob(data=None, mime_type=""))
        pass
