import React, { useState, useRef } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import rehypeRaw from "rehype-raw";
import "./App.css";

function App() {
  const [code, setCode] = useState("");
  const [response, setResponse] = useState("");
  const [loading, setLoading] = useState(false);
  const [copied, setCopied] = useState(false);
  const textareaRef = useRef(null);
  const lineNumbersRef = useRef(null);

  const handleSubmit = async () => {
    if (!code.trim()) return;

    setLoading(true);
    setResponse("");

    try {
      const res = await fetch("http://127.0.0.1:5000/api/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ code }),
      });
      const data = await res.json();
      setResponse(data.response || "No response");
    } catch (err) {
      setResponse("Error: " + err.message);
    }

    setLoading(false);
  };

  const handleCopy = () => {
    navigator.clipboard.writeText(response);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) {
      handleSubmit();
    }
  };

  const handleScroll = (e) => {
    const scrollTop = e.target.scrollTop;
    if (lineNumbersRef.current) {
      lineNumbersRef.current.scrollTop = scrollTop;
    }
  };

  const lineCount = code ? code.split("\n").length : 1;

  const [selectedFont, setSelectedFont] = useState("monospace");

  React.useEffect(() => {
    document.documentElement.style.setProperty("--app-font", selectedFont);
  }, [selectedFont]);

  return (
    <div className="app-container">
      {/* Header */}
      <div className="app-header">
        <h1 className="app-title">AI Code Explainer</h1>
      </div>

      {/* Main Content */}
      <div className="main-content">
        {/* Code Input Section */}
        <div className="code-section">
          <div className="section-header">
            <span className="section-title">Enter your code</span>

            {/* Font Selector */}
            <div className="font-selector">
              <label htmlFor="fontSelect" className="font-label">
                Font:
              </label>
              <select
                id="fontSelect"
                value={selectedFont}
                onChange={(e) => setSelectedFont(e.target.value)}
                className="font-dropdown"
              >
                {[
                  "JetBrains Mono",
                  "Source Code Pro",
                  "Fira Code",
                  "Courier New",
                  "monospace",
                ].map((font) => (
                  <option key={font} value={font}>
                    {font}
                  </option>
                ))}
              </select>
            </div>
          </div>

          <div className="editor-wrapper">
            {/* Line Numbers */}
            <div ref={lineNumbersRef} className="line-numbers">
              {Array.from({ length: lineCount }, (_, i) => (
                <div key={i + 1}>{i + 1}</div>
              ))}
            </div>

            {/* Code Textarea */}
            <textarea
              ref={textareaRef}
              value={code}
              onChange={(e) => setCode(e.target.value)}
              onKeyDown={handleKeyDown}
              onScroll={handleScroll}
              placeholder="Paste your code here..."
              className="code-textarea"
            />
          </div>
        </div>

        {/* Submit Button */}
        <button
          onClick={handleSubmit}
          disabled={loading || !code.trim()}
          className="submit-button"
        >
          {loading ? "Generating..." : "Generate Explanation"}
        </button>

        {/* Loading State */}
        {loading && (
          <div className="loading-container">
            <div className="loading-spinner" />
            <span className="loading-text">Analyzing your code...</span>
          </div>
        )}

        {/* Response Section */}
        {response && !loading && (
          <div className="response-section">
            <div className="response-header">
              <span className="section-title">Explanation</span>
              <button
                onClick={handleCopy}
                className={`copy-button ${copied ? "copied" : ""}`}
              >
                {copied ? "✓ Copied!" : "Copy"}
              </button>
            </div>

            <div className="response-content">
              <ReactMarkdown
                remarkPlugins={[remarkGfm]}
                rehypePlugins={[rehypeRaw]}
              >
                {response}
              </ReactMarkdown>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
