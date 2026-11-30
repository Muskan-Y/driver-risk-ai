import React, { useEffect, useState } from "react";
import axios from "axios";

export default function DriverRanking() {
  const [ranking, setRanking] = useState([]);

  useEffect(() => {
    const fetchRanking = async () => {
      try {
        const res = await axios.get("http://127.0.0.1:8000/drivers/ranking");
        setRanking(res.data);
      } catch (err) {
        setRanking([]);
      }
    };
    fetchRanking();
  }, []);

  return (
    <div>
      <h3>Driver Ranking</h3>
      <ul>
        {ranking.map((d, idx) => (
          <li key={idx}>
            {d.driver_id} - Avg Rating: {d.average_rating} ({d.total_videos} videos)
          </li>
        ))}
      </ul>
    </div>
  );
}