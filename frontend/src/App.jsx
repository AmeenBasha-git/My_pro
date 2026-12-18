import { useEffect, useMemo, useState, useRef } from "react";
import {
  Activity, AlertTriangle, CheckCircle2, CircleHelp, CloudUpload,
  Factory, FileImage, History, RefreshCw, ShieldCheck, XCircle, Camera, Trash2, Folder, BarChart3, Layers
} from "lucide-react";
import CameraInspection from "./CameraInspection";
import Toast from "./Toast";
import ThemeSelector from "./ThemeSelector";

const API_URL = (import.meta.env.VITE_API_URL || "http://127.0.0.1:8000").replace(/\/$/, "");
const MAX_FILE_SIZE = 4 * 1024 * 1024;
const STORAGE_KEY = "industrial-quality-inspection-history-v1";

function readHistory() {
  try { return JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]"); }
  catch { return []; }
}

function MetricCard({ label, value, detail, tone, icon: Icon, index }) {
  return (
    <section className={`metric-card ${tone}`} style={{ animationDelay: `${index * 80}ms` }}>
      <div className="metric-top">
        <span className="metric-icon">
          <Icon size={22} strokeWidth={2} />
        </span>
        <span className="metric-label">{label}</span>
      </div>
      <div className="metric-value" data-value={value}>{value}</div>
      <div className="metric-detail">{detail}</div>
    </section>
  );
}

function ConfidenceMeter({ confidence, decision }) {
  const angle = (confidence / 100) * 180;

  return (
    <div className="confidence-meter">
      <svg viewBox="0 0 200 110" className="meter-svg">
        {/* Background arc */}
        <path
          d="M 20 100 A 80 80 0 0 1 180 100"
          fill="none"
          stroke="var(--surface-sunken)"
          strokeWidth="20"
          strokeLinecap="round"
        />
        {/* Animated confidence arc */}
        <path
          d="M 20 100 A 80 80 0 0 1 180 100"
          fill="none"
          stroke={decision === 'GOOD' ? 'var(--good)' : decision === 'DEFECTIVE' ? 'var(--bad)' : 'var(--warn)'}
          strokeWidth="20"
          strokeLinecap="round"
          strokeDasharray={`${angle * 2.5} ${500}`}
          className="confidence-arc"
        />
        {/* Center text */}
        <text x="100" y="80" textAnchor="middle" className="confidence-text">
          {confidence}%
        </text>
      </svg>
      <div className="meter-label">Confidence Score</div>
    </div>
  );
}

export default function App() {
  const [history, setHistory] = useState(readHistory);
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState("");
  const [threshold, setThreshold] = useState(75);
  const [result, setResult] = useState(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [isDragging, setIsDragging] = useState(false);
  const [toast, setToast] = useState(null);
  const [showCamera, setShowCamera] = useState(false);
  const fileInputRef = useRef(null);

  useEffect(() => { localStorage.setItem(STORAGE_KEY, JSON.stringify(history)); }, [history]);

  useEffect(() => {
    if (!file) { setPreview(""); return; }
    const url = URL.createObjectURL(file);
    setPreview(url);
    return () => URL.revokeObjectURL(url);
  }, [file]);

  const counts = useMemo(() => {
    const good = history.filter(x => x.decision === "GOOD").length;
    const defective = history.filter(x => x.decision === "DEFECTIVE").length;
    const unknown = history.filter(x => x.decision === "UNKNOWN").length;
    const total = history.length;
    return { good, defective, unknown, total, yield: total ? good / total * 100 : 0 };
  }, [history]);

  function showToast(message, type = "info") {
    setToast({ message, type, id: Date.now() });
  }

  function chooseFile(nextFile) {
    setError(""); setResult(null);
    if (!nextFile) { setFile(null); return; }
    if (!nextFile.type.startsWith("image/")) {
      setError("Please select an image.");
      showToast("Please select a valid image file", "error");
      return;
    }
    if (nextFile.size > MAX_FILE_SIZE) {
      setError("Choose an image smaller than 4 MB.");
      showToast("File too large (max 4MB)", "error");
      return;
    }
    setFile(nextFile);
    showToast("Image loaded successfully", "success");
  }

  function handleDragOver(e) {
    e.preventDefault();
    setIsDragging(true);
  }

  function handleDragLeave(e) {
    e.preventDefault();
    setIsDragging(false);
  }

  function handleDrop(e) {
    e.preventDefault();
    setIsDragging(false);
    const droppedFile = e.dataTransfer.files[0];
    if (droppedFile) chooseFile(droppedFile);
  }

  async function inspectProduct() {
    if (!file) {
      setError("Choose a product image first.");
      showToast("No image selected", "error");
      return;
    }
    setBusy(true); setError(""); setResult(null);
    try {
      const body = new FormData();
      body.append("file", file);
      body.append("threshold", String(threshold / 100));
      const response = await fetch(`${API_URL}/inspect`, { method: "POST", body });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Inspection request failed.");

      const record = {
        id: `${Date.now()}-${Math.random().toString(16).slice(2)}`,
        time: new Date().toLocaleString(),
        filename: data.filename,
        predictedClass: data.predicted_class,
        decision: data.decision,
        confidence: data.confidence_percent
      };
      setResult(data);
      setHistory(previous => [record, ...previous].slice(0, 500));

      const toastType = data.decision === "GOOD" ? "success" : data.decision === "DEFECTIVE" ? "error" : "warning";
      showToast(`Inspection complete: ${data.decision}`, toastType);
    } catch (err) {
      const errorMsg = `${err.message} Check that the API is running and VITE_API_URL is correct.`;
      setError(errorMsg);
      showToast("Inspection failed", "error");
    } finally { setBusy(false); }
  }

  function resetHistory() {
    if (window.confirm("Clear all counts and inspection history in this browser?")) {
      setHistory([]); setResult(null);
      showToast("History cleared", "info");
    }
  }

  function clearFile() {
    setFile(null);
    setPreview("");
    setResult(null);
    if (fileInputRef.current) fileInputRef.current.value = "";
  }

  const decisionClass = result?.decision?.toLowerCase();

  return (
    <main className="app-shell">
      <header className="topbar">
        <div className="brand-mark">
          <Factory size={25} />
        </div>
        <div className="header-content">
          <div className="eyebrow">SMART MANUFACTURING · QUALITY CONTROL</div>
          <h1>Product Quality Inspection</h1>
          <p className="subtitle">AI-powered visual inspection for industrial products</p>
        </div>
        <div className="system-status">
          <span className="status-dot pulse" />
          <span>System Online</span>
        </div>
      </header>

      <section className="section-heading">
        <div>
          <div className="eyebrow">OVERVIEW</div>
          <h2>Inspection Dashboard</h2>
          <p>Real-time monitoring of product quality and inspection results.</p>
        </div>
        <div className="yield-pill">
          <Activity size={17} />
          <span>Good Yield: <strong>{counts.yield.toFixed(1)}%</strong></span>
        </div>
      </section>

      <section className="metrics-grid">
        <MetricCard
          label="Good"
          value={counts.good}
          detail=""
          tone="green"
          icon={CheckCircle2}
          index={0}
        />
        <MetricCard
          label="Defective"
          value={counts.defective}
          detail=""
          tone="red"
          icon={XCircle}
          index={1}
        />
        <MetricCard
          label="Unknown / rejected"
          value={counts.unknown}
          detail=""
          tone="amber"
          icon={AlertTriangle}
          index={2}
        />
        <MetricCard
          label="Total inspected"
          value={counts.total}
          detail=""
          tone="blue"
          icon={Layers}
          index={3}
        />
        <MetricCard
          label="Yield"
          value={`${counts.yield.toFixed(1)}%`}
          detail=""
          tone="blue"
          icon={BarChart3}
          index={4}
        />
      </section>

      <section className="content-grid">
        <div className="panel upload-panel">
          <div className="panel-heading">
            <div>
              <div className="eyebrow">IMAGE ANALYSIS</div>
              <h2>Product Inspection</h2>
              <p>Upload an image or use camera to run quality inspection.</p>
            </div>
            <div className="panel-icon"><FileImage size={22} /></div>
          </div>

          <input
            ref={fileInputRef}
            type="file"
            accept="image/png,image/jpeg,image/webp"
            onChange={e => chooseFile(e.target.files?.[0])}
            style={{ display: 'none' }}
          />
          <div
            className={`dropzone ${isDragging ? 'dragging' : ''} ${preview ? 'has-preview' : ''}`}
            onDragOver={handleDragOver}
            onDragLeave={handleDragLeave}
            onDrop={handleDrop}
          >
            {preview ? (
              <div className="preview-container">
                <img className="preview-image" src={preview} alt="Selected product" />
                <button
                  type="button"
                  className="clear-preview"
                  onClick={(e) => {
                    e.preventDefault();
                    clearFile();
                  }}
                >
                  <Trash2 size={16} />
                </button>
              </div>
            ) : (
              <div className="drop-content">
                <div className="upload-icon">
                  {/* Industrial camera illustration matching image.png */}
                  <svg width="120" height="80" viewBox="0 0 120 80" fill="none" stroke="currentColor" strokeWidth="1.5">
                    {/* Lens (left side with ridges) */}
                    <circle cx="30" cy="40" r="18" strokeWidth="2"/>
                    <circle cx="30" cy="40" r="14" strokeWidth="1.5"/>
                    <circle cx="30" cy="40" r="10" strokeWidth="1.5"/>
                    <circle cx="30" cy="40" r="6" strokeWidth="1.5"/>
                    <circle cx="30" cy="40" r="3" fill="currentColor"/>
                    {/* Lens ridges */}
                    <path d="M 15 30 Q 12 40 15 50" strokeWidth="1.5"/>
                    <path d="M 18 28 Q 15 40 18 52" strokeWidth="1"/>

                    {/* Camera body (center box) */}
                    <rect x="45" y="25" width="35" height="30" rx="2" strokeWidth="2"/>
                    <rect x="48" y="28" width="29" height="24" rx="1" strokeWidth="1" opacity="0.5"/>

                    {/* Cable/connector (right side) */}
                    <rect x="80" y="35" width="12" height="10" rx="1" strokeWidth="1.5"/>
                    <line x1="92" y1="40" x2="100" y2="40" strokeWidth="2" strokeLinecap="round"/>
                    <line x1="100" y1="40" x2="105" y2="35" strokeWidth="2" strokeLinecap="round"/>
                    <line x1="100" y1="40" x2="105" y2="45" strokeWidth="2" strokeLinecap="round"/>

                    {/* Mounting bracket (bottom) */}
                    <rect x="52" y="55" width="20" height="4" rx="1" strokeWidth="1.5"/>
                    <circle cx="57" cy="62" r="2" strokeWidth="1.5"/>
                    <circle cx="67" cy="62" r="2" strokeWidth="1.5"/>
                  </svg>
                </div>
                <strong>Drag & drop a product image here</strong>
                <span>JPG, PNG, WEBP (max 4 MB)</span>
              </div>
            )}
          </div>

          <div className="action-buttons">
            <button
              type="button"
              className="browse-button"
              onClick={() => fileInputRef.current?.click()}
            >
              <Folder size={18} />
              Browse
            </button>
            <button
              type="button"
              className="camera-toggle"
              onClick={() => setShowCamera(!showCamera)}
            >
              <Camera size={18} />
              Use Camera
            </button>
          </div>

          {showCamera && <CameraInspection onCapture={chooseFile} />}

          {file && (
            <div className="file-name slide-in">
              <FileImage size={16} />
              <span>{file.name}</span>
              <span className="file-size">{(file.size / 1024).toFixed(1)} KB</span>
            </div>
          )}

          <div className="threshold-section">
            <div className="threshold-row">
              <div>
                <label htmlFor="threshold">Confidence Threshold</label>
                <p>Minimum confidence required for classification</p>
              </div>
              <strong className="threshold-value">{threshold}%</strong>
            </div>
            <input
              id="threshold"
              className="threshold-slider"
              type="range"
              min="50"
              max="99"
              value={threshold}
              onChange={e => setThreshold(Number(e.target.value))}
            />
            <div className="threshold-marks">
              <span>50%</span>
              <span>75%</span>
              <span>99%</span>
            </div>
          </div>

          <button
            className="primary-button"
            onClick={inspectProduct}
            disabled={!file || busy}
          >
            {busy ? (
              <>
                <RefreshCw className="spin" size={18} />
                <span>Analyzing...</span>
              </>
            ) : (
              <>
                <Activity size={18} />
                <span>Run Inspection</span>
              </>
            )}
          </button>

          {error && (
            <div className="message error-message slide-in">
              <AlertTriangle size={18} />
              {error}
            </div>
          )}

          {result && (
            <div className={`result-card ${decisionClass} result-enter`}>
              <div className="result-heading">
                <div className="result-icon">
                  {result.decision === "GOOD" ? (
                    <CheckCircle2 size={32} />
                  ) : result.decision === "DEFECTIVE" ? (
                    <XCircle size={32} />
                  ) : (
                    <AlertTriangle size={32} />
                  )}
                </div>
                <div className="result-title">
                  <span className="eyebrow">INSPECTION RESULT</span>
                  <h3>
                    {result.decision === "GOOD"
                      ? "GOOD · ACCEPT"
                      : result.decision === "DEFECTIVE"
                      ? "DEFECTIVE · REJECT"
                      : "UNKNOWN · REJECT"}
                  </h3>
                  <p className="result-action">{result.action}</p>
                </div>
              </div>

              <ConfidenceMeter
                confidence={result.confidence_percent}
                decision={result.decision}
              />

              <div className="result-stats">
                <div className="stat-item">
                  <span>Predicted Class</span>
                  <strong>{result.predicted_class}</strong>
                </div>
                <div className="stat-item">
                  <span>Confidence</span>
                  <strong>{result.confidence_percent}%</strong>
                </div>
              </div>

              <div className="probability-list">
                <strong>Class Probabilities</strong>
                {Object.entries(result.probabilities).map(([name, value], idx) => (
                  <div
                    className="probability-row"
                    key={name}
                    style={{ animationDelay: `${idx * 60}ms` }}
                  >
                    <span>{name}</span>
                    <div className="probability-track">
                      <div
                        className="probability-fill"
                        style={{
                          width: `${value * 100}%`,
                          animationDelay: `${idx * 60 + 150}ms`
                        }}
                      />
                    </div>
                    <b>{(value * 100).toFixed(1)}%</b>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>

        <aside className="panel info-panel">
          <div className="eyebrow">CLASSIFICATION RULES</div>
          <h2>Classification Rules</h2>

          <div className="rules-list">
            <div className="rule-item good-rule">
              <CheckCircle2 size={24} />
              <div>
                <strong>GOOD</strong>
                <p>Product is within specification (correct type, complete, no visible defect).</p>
              </div>
              <span className="rule-badge">GOOD</span>
            </div>

            <div className="rule-item bad-rule">
              <XCircle size={24} />
              <div>
                <strong>DEFECTIVE</strong>
                <p>Product has a visible defect (e.g., damage, missing part, contamination).</p>
              </div>
              <span className="rule-badge">DEFECTIVE</span>
            </div>

            <div className="rule-item unknown-rule">
              <AlertTriangle size={24} />
              <div>
                <strong>UNKNOWN</strong>
                <p>Product cannot be reliably classified (e.g., unfamiliar type, unclear view).</p>
              </div>
              <span className="rule-badge">UNKNOWN</span>
            </div>
          </div>

          <div className="notice">
            <AlertTriangle size={18} />
            <p>
              <strong>Note:</strong> Confidence alone cannot identify every unfamiliar product.
            </p>
          </div>
        </aside>
      </section>

      <section className="panel history-panel">
        <div className="history-heading">
          <div>
            <div className="eyebrow">AUDIT TRAIL</div>
            <h2>
              <History size={21} /> Recent Inspections
            </h2>
            <p>Inspection history stored locally in browser</p>
          </div>
          <button className="secondary-button" onClick={resetHistory}>
            <Trash2 size={16} />
            Clear History
          </button>
        </div>

        {history.length === 0 ? (
          <div className="empty-state">
            <ShieldCheck size={48} />
            <p>No inspections yet.</p>
          </div>
        ) : (
          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Time</th>
                  <th>Product</th>
                  <th>Result</th>
                  <th>Confidence</th>
                </tr>
              </thead>
              <tbody>
                {history.slice(0, 50).map((item, idx) => (
                  <tr
                    key={item.id}
                    className="table-row-enter"
                    style={{ animationDelay: `${idx * 20}ms` }}
                  >
                    <td className="time-cell">{item.time}</td>
                    <td className="filename">{item.filename}</td>
                    <td>
                      <span className={`decision-badge ${item.decision.toLowerCase()}`}>
                        {item.decision}
                      </span>
                    </td>
                    <td className="confidence-cell">{item.confidence}%</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <footer>
        <span>Industrial Quality Inspection System</span>
        <span>·</span>
        <span>React + FastAPI + TensorFlow</span>
        <span>·</span>
        <span>v2.0</span>
      </footer>

      {toast && (
        <Toast
          message={toast.message}
          type={toast.type}
          onClose={() => setToast(null)}
        />
      )}

      <ThemeSelector />
    </main>
  );
}
