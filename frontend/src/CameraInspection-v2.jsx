import React, { useEffect, useRef, useState } from "react";
import { Camera, CameraOff, Circle, AlertCircle } from "lucide-react";

export default function CameraInspection({ onCapture }) {
  const videoRef = useRef(null);
  const streamRef = useRef(null);
  const [cameraOn, setCameraOn] = useState(false);
  const [error, setError] = useState("");
  const [capturing, setCapturing] = useState(false);

  async function startCamera() {
    setError("");
    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: "environment", width: { ideal: 1280 }, height: { ideal: 720 } },
        audio: false
      });

      streamRef.current = stream;
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
        await videoRef.current.play();
      }
      setCameraOn(true);
    } catch (err) {
      setError("Unable to access camera. Check browser permissions.");
    }
  }

  function stopCamera() {
    streamRef.current?.getTracks().forEach(track => track.stop());
    streamRef.current = null;
    if (videoRef.current) {
      videoRef.current.srcObject = null;
    }
    setCameraOn(false);
  }

  function captureImage() {
    const video = videoRef.current;
    if (!video || !video.videoWidth) {
      setError("Camera is not ready. Please try again.");
      return;
    }

    setCapturing(true);
    const canvas = document.createElement("canvas");
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    const context = canvas.getContext("2d");
    context.drawImage(video, 0, 0);

    canvas.toBlob(blob => {
      if (!blob) {
        setError("Unable to capture image.");
        setCapturing(false);
        return;
      }

      const imageFile = new File(
        [blob],
        `camera-inspection-${Date.now()}.jpg`,
        { type: "image/jpeg" }
      );

      onCapture(imageFile);
      setError("");

      // Flash effect
      setTimeout(() => setCapturing(false), 300);
    }, "image/jpeg", 0.92);
  }

  useEffect(() => {
    return () => {
      streamRef.current?.getTracks().forEach(track => track.stop());
    };
  }, []);

  return (
    <section className="camera-section">
      <div className={`camera-preview ${cameraOn ? 'active' : ''}`}>
        <video
          ref={videoRef}
          autoPlay
          muted
          playsInline
          className="camera-video"
        />
        {capturing && <div className="camera-flash" />}
        {!cameraOn && (
          <div className="camera-placeholder">
            <Camera size={48} />
            <p>Camera ready</p>
          </div>
        )}
      </div>

      <div className="camera-controls">
        {!cameraOn ? (
          <button type="button" className="camera-button start" onClick={startCamera}>
            <Camera size={20} />
            <span>Start Camera</span>
          </button>
        ) : (
          <>
            <button type="button" className="camera-button capture" onClick={captureImage}>
              <Circle size={24} />
              <span>Capture</span>
            </button>
            <button type="button" className="camera-button stop" onClick={stopCamera}>
              <CameraOff size={20} />
              <span>Stop</span>
            </button>
          </>
        )}
      </div>

      {error && (
        <div className="camera-error">
          <AlertCircle size={16} />
          <span>{error}</span>
        </div>
      )}
    </section>
  );
}
