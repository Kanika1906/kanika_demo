import { useState } from "react";
import Analyze from "./pages/Analyze";
import Result from "./pages/Result";

export default function App() {
  const [result, setResult] = useState(null);

  return (
    <>
      {result ? (
        <Result data={result} setResult={setResult} />
      ) : (
        <Analyze setResult={setResult} />
      )}
    </>
  );
}