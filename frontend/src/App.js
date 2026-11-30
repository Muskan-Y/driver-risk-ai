import React, { useState } from "react";
import UploadVideo from "./components/UploadVideo";
import Results from "./components/Results";
import DriverRanking from "./components/DriverRanking";

function App() {
  const [videoId, setVideoId] = useState(null);

  return (
    <div style={{ padding: "20px" }}>
      <h1>Driver Risk AI Dashboard</h1>
      <UploadVideo onAnalyzed={(vid) => setVideoId(vid)} />
      <Results videoId={videoId} />
      <DriverRanking />
    </div>
  );
}

export default App;