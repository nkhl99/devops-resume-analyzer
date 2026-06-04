import { useState } from "react";
import axios from "axios";
import "./App.css";
const API_URL = import.meta.env.VITE_API_URL;

function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const uploadResume = async () => {
    if (!file) return;

    setLoading(true);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const uploadResponse = await axios.post(
        `${API_URL}/upload-resume`,
        formData
      );

      const taskId = uploadResponse.data.task_id;

      let completed = false;

      while (!completed) {

      await new Promise(
        (resolve) => setTimeout(resolve, 3000)
      );

      const analysisResponse = await axios.get(
        `${API_URL}/analysis/${taskId}`
      );

      console.log(
        "Analysis Status:",
        analysisResponse.data
      );

      if (
        analysisResponse.data.status === "SUCCESS"
      ) {
        setResult(
          analysisResponse.data.result
        );

        completed = true;
      }
    }
    } catch (err) {
      console.error(err);
      alert("Upload failed");
    }

    setLoading(false);
  };

  return (
    <div className="container">
      <div className="hero">
        <h1>🚀 Resume Analyzer</h1>
        <p>AI Powered ATS Resume Review</p>
      </div>

      <div className="upload-card">
        <input
          type="file"
          accept=".pdf"
          onChange={(e) => setFile(e.target.files[0])}
        />

        <button onClick={uploadResume}>
          Analyze Resume
        </button>
      </div>

      {loading && (
        <div className="loading">
          <div className="spinner"></div>
          <p>Analyzing Resume...</p>
        </div>
      )}

      {result && (
        <>
          <div className="score-card">
            <h2 className="score-number">ATS Compatibility Score</h2>

            <div className="progress">
              <div
                className="progress-fill"
                style={{
                  width: `${result.ats_score}%`,
                }}
              ></div>
            </div>

            <h1 className="score-number">
              {result.ats_score}%
            </h1>
          </div>

          <div className="card">
            <h2>Experience Level</h2>
            <p>{result.level}</p>
          </div>

          <div className="card">
            <h2>Summary</h2>
            <p>{result.summary}</p>
          </div>

          <div className="card">
            <h2>Strengths</h2>

            <ul>
              {result.strengths.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>
          </div>

          <div className="card">
            <h2>Missing Skills</h2>

            <ul>
              {result.missing_skills.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>
          </div>

          <div className="card">
            <h2>Recommendations</h2>

            <ul>
              {result.recommendations.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>
          </div>
        </>
      )}
    </div>
  );
}

export default App;