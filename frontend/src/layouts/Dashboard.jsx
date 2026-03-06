import { useState } from "react";
import Sidebar from "../components/Sidebar";
import RiskDashboard from "../modules/RiskDashboard";
import ComplianceDashboard from "../modules/ComplianceDashboard";
import QADashboard from "../modules/QADashboard";

export default function Dashboard() {
  const [activeModule, setActiveModule] = useState("risk");

  return (
    <div className="flex h-screen bg-gray-100">

      {/* Sidebar */}
      <Sidebar
        activeModule={activeModule}
        setActiveModule={setActiveModule}
      />

      {/* Main Section */}
      <div className="flex flex-col flex-1">

        {/* Top Bar */}
        <div className="h-16 bg-white border-b flex items-center justify-between px-8">
          <h1 className="text-xl font-semibold">
            {activeModule === "risk" && "Risk Analyst"}
            {activeModule === "compliance" && "Charge Compliance Analyst"}
            {activeModule === "qa" && "Lease Q&A"}
          </h1>

          <div className="text-sm text-gray-500">
            LeaseGuard AI Dashboard
          </div>
        </div>

        {/* Content Area */}
        <div className="flex-1 overflow-y-auto p-8">
          {activeModule === "risk" && <RiskDashboard />}
          {activeModule === "compliance" && <ComplianceDashboard />}
          {activeModule === "qa" && <QADashboard />}
        </div>

      </div>
    </div>
  );
}
