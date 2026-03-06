import { useState } from "react";
import UploadCard from "../components/UploadCard";
import RiskPanel from "../components/RiskPanel";
import AskPanel from "../components/AskPanel";

export default function RiskDashboard() {
  const [analysisResult, setAnalysisResult] = useState(null);

  return (
    <div className="space-y-8">
      <UploadCard onAnalysisComplete={setAnalysisResult} />

      {analysisResult && (
        <>
          <RiskPanel
            risks={analysisResult.risks}
            riskScore={analysisResult.risk_score}
            executiveSummary={analysisResult.executive_summary}
          />
          <AskPanel />
        </>
      )}
    </div>
  );
}
