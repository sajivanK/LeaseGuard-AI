import RiskCard from "./RiskCard";
import ScoreMeter from "./ScoreMeter";
import jsPDF from "jspdf";

export default function RiskPanel({ risks = [], riskScore, executiveSummary }) {

  const score = riskScore?.score || 0;
  const level = riskScore?.risk_level || "Low";

  const getColor = () => {
    if (score >= 70) return "text-red-600";
    if (score >= 40) return "text-yellow-600";
    return "text-green-600";
  };

  const getBgColor = () => {
    if (score >= 70) return "bg-red-50 border-red-200";
    if (score >= 40) return "bg-yellow-50 border-yellow-200";
    return "bg-green-50 border-green-200";
  };

  const downloadReport = () => {
    const doc = new jsPDF();

    doc.setFontSize(16);
    doc.text("LeaseGuard AI - Risk Report", 10, 10);

    doc.setFontSize(12);
    doc.text(`Risk Score: ${score}/100`, 10, 25);
    doc.text(`Risk Level: ${level}`, 10, 35);

    let y = 50;
    doc.text("Key Risk Drivers:", 10, y);
    y += 10;

    riskScore?.drivers?.forEach(driver => {
      doc.text(`- ${driver.risk} (+${driver.weight})`, 10, y);
      y += 10;
    });

    if (executiveSummary) {
      y += 10;
      doc.text("Executive Summary:", 10, y);
      y += 10;
      doc.text(doc.splitTextToSize(executiveSummary, 180), 10, y);
    }

    doc.save("Lease_Risk_Report.pdf");
  };

  return (
    <div className="space-y-6">

      {/* 🔥 Risk Score Section */}
      {riskScore && (
        <div className={`border rounded-lg p-6 transition-all duration-700 ${getBgColor()}`}>
          <h2 className="text-lg font-semibold text-gray-900">
            Lease Risk Score
          </h2>

          <div className="flex items-center justify-between mt-6">
            <div className="flex items-center gap-8">
              <ScoreMeter score={score} />

              <div>
                <p className={`text-3xl font-bold ${getColor()}`}>
                  {score} / 100
                </p>
                <p className="text-sm text-gray-600 mt-1">
                  Risk Level: <span className="font-medium">{level}</span>
                </p>
              </div>
            </div>

            <div className="text-right">
              <p className="text-sm text-gray-500">
                AI Risk Intelligence Model
              </p>
            </div>
          </div>

          {/* Key Drivers */}
          {riskScore.drivers?.length > 0 && (
            <div className="mt-6">
              <p className="text-sm font-medium text-gray-700">
                Key Risk Drivers:
              </p>
              <ul className="mt-2 space-y-1 text-sm text-gray-600">
                {riskScore.drivers.slice(0, 3).map((driver, index) => (
                  <li key={index}>
                    • {driver.risk} (+{driver.weight})
                  </li>
                ))}
              </ul>
            </div>
          )}

          {/* Executive Summary */}
          {executiveSummary && (
            <div className="mt-6 p-4 bg-white border rounded-lg">
              <h3 className="font-semibold text-gray-800">
                Executive Summary
              </h3>
              <p className="mt-2 text-sm text-gray-600">
                {executiveSummary}
              </p>
            </div>
          )}

          {/* Download Button */}
          <button
            onClick={downloadReport}
            className="mt-6 px-4 py-2 bg-gray-900 text-white rounded-md hover:bg-gray-800 transition"
          >
            Download Risk Report (PDF)
          </button>
        </div>
      )}

      {/* 🔍 Risk Details */}
      <div className="space-y-4">
        <h2 className="text-lg font-semibold text-gray-900">
          Risk Intelligence Details
        </h2>

        <p className="text-sm text-gray-500">
          The following potential risk indicators were identified by LeaseGuard AI.
        </p>

        {!risks || risks.length === 0 ? (
          <p className="text-sm text-gray-600">
            No significant risk indicators detected.
          </p>
        ) : (
          <div className="space-y-4">
            {risks.map((risk, index) => (
              <RiskCard key={index} risk={risk} />
            ))}
          </div>
        )}
      </div>

    </div>
  );
}
