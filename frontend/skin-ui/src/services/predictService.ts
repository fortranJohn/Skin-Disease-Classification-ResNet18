import axios from "axios";

export interface PredictionResult {
  prediction: string;
  confidence: number;
}

export const predictImage = async (file: File): Promise<PredictionResult> => {
  const formData = new FormData();
  formData.append("image", file);

  const response = await axios.post(
    "http://localhost:8000/predict",
    formData, 
    {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    }
 );
  return response.data;
};