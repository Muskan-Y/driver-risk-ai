import React, { useState } from "react";
import axios from "axios";

export default function UploadVideo({ onAnalyzed }) {
  const [driverId, setDriverId] = useState("");
  const [videoFile, setVideoFile] = useState(null);
  const [message, setMessage] = useState("");

  const handleUpload = async () => {
    if (!driverId || !videoFile) {
      setMessage("Driver ID and video required");
      return;
    }

    try {
      setMessage("Uploading video...");

      const formData = new FormData();
      formData.append("driver_id", driverId);
      formData.append("video", videoFile);

      // 1️⃣ Upload
      const uploadRes = await axios.post(
        "http://127.0.0.1:8000/upload-video",
        formData
      );

      const videoId = uploadRes.data.video_id;

      setMessage("Analyzing video...");

      // 2️⃣ Analyze
      await axios.post(
        `http://127.0.0.1:8000/analyze-video/${videoId}`
      );

      setMessage("Analysis completed ✅");
      onAnalyzed(videoId);

    } catch (err) {
      console.error(err);
      setMessage("Upload or analysis failed ❌");
    }
  };

  return (
    <div>
      <h3>Upload Video</h3>
      <input
        type="text"
        placeholder="Driver ID"
        value={driverId}
        onChange={(e) => setDriverId(e.target.value)}
      />
      <br />
      <input
        type="file"
        accept="video/*"
        onChange={(e) => setVideoFile(e.target.files[0])}
      />
      <br />
      <button onClick={handleUpload}>Upload</button>
      <p>{message}</p>
    </div>
  );
}