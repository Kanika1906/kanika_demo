export default function SkinSelector({ setSkin }) {
  const types = [
    "Oily", "Dry", "Combination", "Normal",
    "Sensitive", "Acne-prone", "Mature", "All Skin Types"
  ];

  return (
    <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-6">

      {types.map((t) => (
        <div
          key={t}
          onClick={() => setSkin(t.toLowerCase())}
          className="glass p-4 text-center cursor-pointer hover:border-green-400 transition"
        >
          {t}
        </div>
      ))}

    </div>
  );
}