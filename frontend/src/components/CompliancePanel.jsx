import { useState } from "react";
import ScoreMeter from "./ScoreMeter";


export default function CompliancePanel({ result, onComplianceComplete }) {
  const [leaseFile, setLeaseFile] = useState(null);
  const [invoiceFile, setInvoiceFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    if (!leaseFile || !invoiceFile) return;

    const formData = new FormData();
    formData.append("lease_file", leaseFile);
    formData.append("invoice_file", invoiceFile);

    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/compliance-analyze", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      onComplianceComplete(data);
    } catch (error) {
      console.error("Compliance analysis failed:", error);
    }

    setLoading(false);
  };

  const score = result?.compliance_score || 0;

  const getScoreColor = () => {
    if (score >= 80) return "text-green-600";
    if (score >= 50) return "text-yellow-600";
    return "text-red-600";
  };

  const getComplianceLabel = () => {
    if (score >= 80) return "Mostly Compliant";
    if (score >= 50) return "Partially Compliant";
    return "High Compliance Risk";
  };

  return (
    <div className="space-y-8">

      {/* Upload Section */}
      <div className="bg-white p-6 rounded-xl shadow-sm border">
        <h2 className="text-xl font-semibold mb-6">
          Charge Compliance Analysis
        </h2>

        <div className="space-y-4">
          <input
            type="file"
            onChange={(e) => setLeaseFile(e.target.files[0])}
            className="block w-full border rounded-md p-2"
          />

          <input
            type="file"
            onChange={(e) => setInvoiceFile(e.target.files[0])}
            className="block w-full border rounded-md p-2"
          />

          <button
            onClick={handleSubmit}
            disabled={loading}
            className="mt-2 px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white rounded-lg transition shadow-sm disabled:opacity-50"
          >
            {loading ? "Analyzing..." : "Analyze Compliance"}
          </button>
        </div>
      </div>

      {/* Results Section */}
      {result && (
        <div className="bg-white p-6 rounded-xl shadow-sm border space-y-8 transition-all duration-300">

          {/* Score */}
          <div className="flex items-center gap-8">

            <ScoreMeter score={score} />

            <div>
              <p className="text-sm text-gray-500">
                Compliance Score
              </p>
              <p className="text-xl font-semibold mt-1">
                {getComplianceLabel()}
              </p>
            </div>

          </div>


          {/* Allowed Items */}
          <div>
            <h3 className="font-semibold text-green-600 mb-3">
              Allowed Charges
            </h3>
            <div className="space-y-2">
              {result.allowed.map((item, idx) => (
                <div key={idx} className="text-sm text-gray-700">
                  ✔ {item.line}
                </div>
              ))}
            </div>
          </div>

          {/* Not Allowed Items */}
          <div>
            <h3 className="font-semibold text-red-600 mb-3">
              Not Supported by Lease
            </h3>
            <div className="space-y-2">
              {result.not_allowed.map((item, idx) => (
                <div key={idx} className="text-sm text-gray-700">
                  ✖ {item.line}
                </div>
              ))}
            </div>
          </div>

          {/* Executive Summary */}
          <div className="bg-gray-50 p-5 rounded-lg border">
            <h3 className="font-semibold mb-2">
              Executive Summary
            </h3>
            <p className="text-sm text-gray-700 leading-relaxed">
              {result.summary}
            </p>
          </div>

        </div>
      )}
    </div>
  );
}
