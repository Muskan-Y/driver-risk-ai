import React, { useEffect, useState } from "react";
import axios from "axios";

export default function Results({ videoId }) {
  const [result, setResult] = useState(null);

  useEffect(() => {
    if (!videoId) return;

    const fetchResult = async () => {
      try {
        const res = await axios.get(`http://127.0.0.1:8000/results/${videoId}`);
        setResult(res.data);
      } catch (err) {
        setResult({ error: "Failed to fetch result" });
      }
    };

    fetchResult();
  }, [videoId]);

  if (!videoId) return null;

  return (
    <div>
      <h3>Video Analysis Result</h3>
      {result ? (
        <pre>{JSON.stringify(result, null, 2)}</pre>
      ) : (
        <p>Loading...</p>
      )}
    </div>
  );
}