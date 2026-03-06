import { useState } from "react";

export default function AskPanel() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleAsk = async () => {
    if (!question.trim()) return;

    setLoading(true);

    try {
      const res = await fetch("http://127.0.0.1:8000/ask", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question }),
      });

      const data = await res.json();
      setAnswer(data);
    } catch (err) {
      alert("Failed to fetch answer");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white border rounded-xl p-6 shadow-sm">
      <h2 className="text-lg font-semibold text-gray-900 mb-2">
        Ask the Lease
      </h2>

      <p className="text-sm text-gray-500 mb-4">
        Ask a question about this lease. Answers are generated strictly from the document.
      </p>

      <div className="flex gap-3">
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="e.g. What is the termination notice period?"
          className="flex-1 px-4 py-2 border rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-primary"
        />

        <button
          onClick={handleAsk}
          disabled={!question || loading}
          className={`px-5 py-2 rounded-md text-sm font-medium transition
            ${
              question && !loading
                ? "bg-primary text-white hover:bg-blue-700"
                : "bg-gray-200 text-gray-400 cursor-not-allowed"
            }`}
        >
          {loading ? "Thinking…" : "Ask"}
        </button>
      </div>

      {answer && (
        <div className="mt-5 border-t pt-4">
          <p className="text-sm font-medium text-gray-900 mb-1">Answer</p>
          <p className="text-sm text-gray-700">{answer.answer}</p>

          {answer.sources?.length > 0 && (
            <details className="mt-3">
              <summary className="cursor-pointer text-xs text-gray-500">
                View source clauses
              </summary>

              <ul className="mt-2 text-xs text-gray-600 list-disc pl-5 space-y-1">
                {answer.sources.map((src, idx) => (
                  <li key={idx}>{src}</li>
                ))}
              </ul>
            </details>
          )}
        </div>
      )}
    </div>
  );
}