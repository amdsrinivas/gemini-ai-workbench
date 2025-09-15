import asyncio

class QueueFactory:
    __DATA_QUEUE:asyncio.Queue = asyncio.Queue()
    __RESPONSE_QUEUE:asyncio.Queue = asyncio.Queue()
    AUDIO_FRAMES_CAPTURED = 0
    VIDEO_FRAMES_CAPTURED = 0
    DATA_LOCK = asyncio.Lock()
    RESPONSE_LOCK = asyncio.Lock()

    @staticmethod
    async def post_audio(audio_frame_data:dict) -> None:
        #await QueueFactory.__AUDIO_QUEUE.put(audio_frame_data)
        async with QueueFactory.DATA_LOCK:
            QueueFactory.AUDIO_FRAMES_CAPTURED += 1

    @staticmethod
    async def post_video(video_frame_data:dict) -> None:
        #await QueueFactory.__VIDEO_QUEUE.put(video_frame_data)
        async with QueueFactory.DATA_LOCK:
            QueueFactory.VIDEO_FRAMES_CAPTURED += 1
            print(f"Received a new video frame : {video_frame_data}\n")
            await QueueFactory.__DATA_QUEUE.put(video_frame_data)

    @staticmethod
    async def clear_factory():
        async with QueueFactory.DATA_LOCK:
            QueueFactory.__DATA_QUEUE = asyncio.Queue()
            QueueFactory.AUDIO_FRAMES_CAPTURED = 0
            QueueFactory.VIDEO_FRAMES_CAPTURED = 0

        QueueFactory.__RESPONSE_QUEUE = asyncio.Queue() ## TODO: Move this under a lock too.
