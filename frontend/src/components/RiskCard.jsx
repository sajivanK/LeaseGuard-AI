export default function RiskCard({ risk }) {
  return (
    <div className="border rounded-lg p-4 bg-white hover:shadow-sm transition">
      <div className="flex items-start gap-3">
        <div className="text-danger text-xl">⚠️</div>

        <div className="flex-1">
          <h3 className="font-medium text-gray-900">
            {risk.risk}
          </h3>

          <div className="flex items-center gap-2 mt-1 text-sm">
            <span className="px-2 py-0.5 rounded-full bg-gray-100 text-gray-600">
              Confidence: {risk.confidence}
            </span>

            <span className="px-2 py-0.5 rounded-full bg-gray-100 text-gray-600">
              {risk.source}
            </span>
          </div>

          <p className="mt-3 text-sm text-gray-600">
            {risk.explanation}
          </p>

          <p className="mt-2 text-xs text-gray-400 italic">
            {risk.tag}
          </p>
        </div>
      </div>
    </div>
  );
}