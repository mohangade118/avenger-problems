import React, { useState } from "react";
import "./App.css";
import WordSearchGrid from "./WordSearchGrid";

function App() {
  const [text, setText] = useState("");
  const [image, setImage] = useState(null);
  const [imagePreview, setImagePreview] = useState(null);
  const [response, setResponse] = useState("");
  const [responseObject, setResponseObject] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleImageChange = (e) => {
    const file = e.target.files[0];
    setImage(file);

    if (file) {
      const reader = new FileReader();
      reader.onloadend = () => {
        setImagePreview(reader.result);
      };
      reader.readAsDataURL(file);
    } else {
      setImagePreview(null);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setResponse("");
    setResponseObject(null);

    try {
      const formData = new FormData();
      formData.append("text", text);
      formData.append("image", image);

      const res = await fetch("http://localhost:8000/process-image", {
        method: "POST",
        body: formData,
      });

      const data = await res.json();

      // Store the response object for WordSearchGrid
      setResponseObject(data);

      // Format response to show structured data
      if (data.alphabet_grid) {
        const formattedResponse = {
          message: data.message,
          received_text: data.received_text,
          image_name: data.image_name,
          total_alphabets: data.total_alphabets,
          alphabet_grid: data.grid_display,
          extracted_text: data.extracted_text
        };
        setResponse(JSON.stringify(formattedResponse, null, 2));
      } else {
        setResponse(JSON.stringify(data, null, 2));
      }
    } catch (error) {
      setResponse(`Error: ${error.message}`);
      setResponseObject(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <div className="upload-card">
        <div className="card-header">
          <h1>📤 File Upload</h1>
          <p className="subtitle">Upload your files with a message</p>
        </div>

        <form onSubmit={handleSubmit} className="upload-form">
          <div className="form-group">
            <label htmlFor="text-input">Message</label>
            <input
              id="text-input"
              type="text"
              className="text-input"
              placeholder="Enter your message here..."
              value={text}
              onChange={(e) => setText(e.target.value)}
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="file-input">Upload Image</label>
            <div className="file-input-wrapper">
              <input
                id="file-input"
                type="file"
                accept="image/*"
                onChange={handleImageChange}
                className="file-input"
                required
              />
              <label htmlFor="file-input" className="file-label">
                <span className="file-icon">📁</span>
                <span className="file-text">
                  {image ? image.name : "Choose a file..."}
                </span>
              </label>
            </div>
          </div>

          {imagePreview && (
            <div className="image-preview">
              <img src={imagePreview} alt="Preview" />
            </div>
          )}

          <button
            type="submit"
            className={`submit-button ${loading ? 'loading' : ''}`}
            disabled={loading}
          >
            {loading ? (
              <>
                <span className="spinner"></span>
                Uploading...
              </>
            ) : (
              <>
                <span>🚀</span>
                Send
              </>
            )}
          </button>
        </form>
      </div>

      {responseObject && responseObject.grid && responseObject.words && (
        <WordSearchGrid response={responseObject} />
      )}
    </div>
  );
}

export default App;