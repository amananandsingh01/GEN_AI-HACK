import React, { useState } from 'react';
import './App.css';

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleUpload = async () => {
    if (!file) return;
    const formData = new FormData();
    formData.append('resume', file);
    const res = await fetch('http://localhost:5000/api/upload', {
      method: 'POST',
      body: formData,
    });
    const data = await res.json();
    setResult(data);
  };

  return (
    <div className="App">
      <h1>Resume Analysis App</h1>
      <input type="file" accept="application/pdf" onChange={handleFileChange} />
      <button onClick={handleUpload}>Upload & Analyze</button>
      {result && (
        <div>
          <h2>Highlights</h2>
          <ul>
            {result.highlights.map((item, idx) => <li key={idx}>{item}</li>)}
          </ul>
          <h2>Rating: {result.rating}/10</h2>
          <h2>Suggestions</h2>
          <ul>
            <li><b>Skills:</b> {result.suggestions.skills}</li>
            <li><b>Projects:</b> {result.suggestions.projects}</li>
          </ul>
          <h2>Summary</h2>
          <p>{result.summary}</p>
        </div>
      )}
    </div>
  );
}

export default App;
