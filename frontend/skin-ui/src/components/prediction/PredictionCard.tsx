interface Props {
  prediction: string;
  confidence: number;
}

const PredictionCard = ({ prediction, confidence }: Props) => {
  return (
    <div className="mt-8 p-6 bg-white rounded-xl shadow-md w-80 text-center">
      <h2 className="text-xl font-bold mb-2">Prediction Result</h2>

      <p className="text-lg text-gray-700">
        {prediction}
      </p>

      <p className="mt-3 text-sm text-gray-500">
        Confidence: {(confidence * 100).toFixed(2)}%
      </p>
    </div>
  );
};

export default PredictionCard;