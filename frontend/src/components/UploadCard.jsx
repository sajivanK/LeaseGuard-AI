import { useState } from "react";

export default function UploadCard({ onAnalysisComplete }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleAnalyze = async () => {
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    setLoading(true);

    try {
      const res = await fetch("http://127.0.0.1:8000/analyze", {
        method: "POST",
        body: formData,
      });

      const data = await res.json();
      onAnalysisComplete(data);
    } catch (err) {
      alert("Failed to analyze lease");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white border rounded-xl p-6 shadow-sm">
      <h2 className="text-lg font-semibold text-gray-900 mb-2">
        Upload Lease Document
      </h2>

      <p className="text-sm text-gray-500 mb-4">
        Upload a lease PDF to analyze potential contractual risks.
      </p>

      <div className="flex items-center gap-4">
        <input
          type="file"
          accept=".pdf"
          onChange={(e) => setFile(e.target.files[0])}
          className="block w-full text-sm text-gray-600
                     file:mr-4 file:py-2 file:px-4
                     file:rounded-md file:border-0
                     file:text-sm file:font-medium
                     file:bg-gray-100 file:text-gray-700
                     hover:file:bg-gray-200"
        />

        <button
          onClick={handleAnalyze}
          disabled={!file || loading}
          className={`px-5 py-2 rounded-md text-sm font-medium transition
            ${
              file && !loading
                ? "bg-primary text-white hover:bg-blue-700"
                : "bg-gray-200 text-gray-400 cursor-not-allowed"
            }`}
        >
          {loading ? "Analyzing…" : "Analyze Lease"}
        </button>
      </div>
    </div>
  );
}