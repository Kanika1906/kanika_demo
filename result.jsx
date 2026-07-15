import { PieChart, Pie, Cell } from "recharts";

export default function Result({ data, setResult }) {

  const chartData = [
    { name: "Safe", value: data.safe.length },
    { name: "Caution", value: data.caution.length },
    { name: "Harmful", value: data.harmful.length },
  ];

  const COLORS = ["#00ffcc", "#ffaa00", "#ff4444"];

  return (
    <div className="min-h-screen p-10">

      <button
        onClick={() => setResult(null)}
        className="mb-6 px-4 py-2 glass"
      >
        ← Back
      </button>

      <h1 className="text-3xl mb-8">Product Analysis</h1>

      <div className="grid md:grid-cols-2 gap-8">

        {/* CHART */}
        <div className="glass p-6 flex justify-center">
          <PieChart width={250} height={250}>
            <Pie
              data={chartData}
              innerRadius={60}
              outerRadius={90}
              dataKey="value"
            >
              {chartData.map((_, i) => (
                <Cell key={i} fill={COLORS[i]} />
              ))}
            </Pie>
          </PieChart>
        </div>

        {/* SCORE */}
        <div className="glass p-6 flex flex-col justify-center items-center">
          <div className="text-5xl text-green-400">{data.score}</div>
          <p className="text-gray-400">Safety Score</p>
        </div>

      </div>

      {/* RECOMMENDATIONS */}
      <div className="mt-10 glass p-6">
        <h2 className="text-xl mb-4">Recommendations</h2>
        {data.recommendations.map((r, i) => (
          <p key={i} className="mb-2">• {r}</p>
        ))}
      </div>

      {/* INGREDIENTS */}
      <div className="mt-10 glass p-6">
        <h2 className="text-xl mb-4">Safe Ingredients</h2>
        {data.safe.map((i, idx) => (
          <div key={idx} className="mb-2 text-green-400">{i}</div>
        ))}
      </div>

    </div>
  );
}