import uuid
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, Form

router = APIRouter()

VIDEO_STORAGE = Path("app/storage/videos")
VIDEO_STORAGE.mkdir(parents=True, exist_ok=True)


@router.post("/upload-video")
async def upload_video(
    driver_id: str = Form(...),
    video: UploadFile = File(...)
):
    video_uuid = str(uuid.uuid4())
    file_extension = video.filename.split(".")[-1]

    # embed driver_id in filename
    video_filename = f"{driver_id}__{video_uuid}.{file_extension}"
    video_path = VIDEO_STORAGE / video_filename

    with open(video_path, "wb") as f:
        f.write(await video.read())

    return {
        "message": "Video uploaded successfully",
        "video_id": f"{driver_id}__{video_uuid}",
        "driver_id": driver_id,
        "filename": video_filename
    }