import { useState } from "react";
import axios from "axios";
import SkinSelector from "../components/SkinSelector";

export default function Analyze({ setResult }) {
  const [ingredients, setIngredients] = useState("");
  const [skin, setSkin] = useState("normal");
  const [loading, setLoading] = useState(false);

  const analyze = async () => {
    setLoading(true);

    const res = await axios.post("http://127.0.0.1:5000/analyze", {
      ingredients,
      skinType: skin,
    });

    setResult(res.data);
    setLoading(false);
  };

  return (
    <div className="min-h-screen flex items-center justify-center px-6">

      <div className="w-full max-w-4xl glass p-8">

        <h1 className="text-4xl font-semibold text-center mb-2">
          Analyze Your <span className="text-green-400">Product</span>
        </h1>

        <p className="text-center text-gray-400 mb-6">
          Upload or enter ingredients for analysis
        </p>

        {/* TEXT INPUT */}
        <textarea
          className="w-full p-4 rounded-xl bg-black/40 border border-white/10 focus:outline-none"
          placeholder="Paste ingredients (comma separated)..."
          onChange={(e) => setIngredients(e.target.value)}
        />

        {/* SKIN TYPE */}
        <SkinSelector setSkin={setSkin} />

        {/* BUTTON */}
        <button
          onClick={analyze}
          className="w-full mt-6 py-3 glow-btn"
        >
          {loading ? "Analyzing..." : "Analyze Product"}
        </button>

      </div>
    </div>
  );
}