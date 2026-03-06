import { useState } from "react";
import CompliancePanel from "../components/CompliancePanel";

export default function ComplianceDashboard() {
  const [result, setResult] = useState(null);

  return (
    <div className="space-y-8">
      <CompliancePanel
        result={result}
        onComplianceComplete={setResult}
      />
    </div>
  );
}
