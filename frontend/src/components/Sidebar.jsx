export default function Sidebar({ activeModule, setActiveModule }) {
  const menuItem = (id, label) => (
    <button
      onClick={() => setActiveModule(id)}
      className={`w-full text-left px-4 py-3 rounded-md transition ${
        activeModule === id
          ? "bg-black text-white"
          : "hover:bg-gray-200"
      }`}
    >
      {label}
    </button>
  );

  return (
    <div className="w-64 bg-white border-r p-6 space-y-4">
      <h1 className="text-xl font-bold mb-6">
        LeaseGuard AI
      </h1>

      {menuItem("risk", "Risk Analyst")}
      {menuItem("compliance", "Compliance Analyst")}
      {menuItem("qa", "Lease Q&A")}
    </div>
  );
}
