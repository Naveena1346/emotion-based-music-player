import { useRef, useState } from "react";

export default function Webcam({ onResult }) {
  const videoRef = useRef(null);
  const canvasRef = useRef(null);
  const [streaming, setStreaming] = useState(false);
  const [loading, setLoading] = useState(false);

  const startCamera = async () => {
    const stream = await navigator.mediaDevices.getUserMedia({ video: true });
    videoRef.current.srcObject = stream;
    setStreaming(true);
  };

  const captureAndSend = async () => {
    try {
      setLoading(true);

      const video = videoRef.current;
      const canvas = canvasRef.current;
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;

      const ctx = canvas.getContext("2d");
      ctx.drawImage(video, 0, 0);

      const blob = await new Promise((resolve) =>
        canvas.toBlob(resolve, "image/jpeg")
      );

      const formData = new FormData();
      formData.append("file", blob, "frame.jpg");

      const res = await fetch("http://127.0.0.1:8000/emotion/face", {
        method: "POST",
        body: formData,
      });

      if (!res.ok) throw new Error("Backend not reachable");

      const data = await res.json();
      onResult(data);
    } catch (err) {
      alert("Backend not reachable. Is FastAPI running?");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <video ref={videoRef} autoPlay playsInline width={320} />
      <canvas ref={canvasRef} style={{ display: "none" }} />

      <div style={{ marginTop: 10 }}>
        <button onClick={startCamera} disabled={streaming}>
          Start Camera
        </button>
        <button onClick={captureAndSend} disabled={!streaming || loading}>
          {loading ? "Detecting..." : "Detect Emotion"}
        </button>
      </div>
    </div>
  );
}