import { useState } from "react";
import UploadBox from "./components/upload/UploadBox";
import ImagePreview from "./components/upload/ImagePreview";
import PredictionCard from "./components/prediction/PredictionCard";
import { predictImage } from "./services/predictService";

function App() {
    const [image, setImage] = useState<File | null>(null);
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState<{ prediction: string; confidence: number } | null>(null);

    const handlePredict = async () => {
        if (!image) return;
        setLoading(true);
        setResult(null);
        try {
            const res = await predictImage(image);
            setResult(res);
        } catch (error) {
            console.error("Prediction failed. Please try again.", error);
        } finally {
            setLoading(false);
        }
    }
  return (
    <div className="min-h-screen bg-gray-100">
      <h1 className="text-4xl font-bold text-center pt-20">
        AI Skin Disease Detector
      </h1>
      <UploadBox onImageSelect={(file) => setImage(file)} />

        {image && (
           <div className="flex flex-col items-center">
    <ImagePreview imageUrl={URL.createObjectURL(image)} />

    <button
      onClick={handlePredict}
      disabled={loading}
      className="mt-6 px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:bg-gray-400"
    >
      {loading ? "Analyzing..." : "Analyze Image"}
    </button>
  </div>
                   )}
        {result && (
            <PredictionCard prediction={result.prediction} confidence={result.confidence} />
        )}
    </div>
  );
}


export default App;