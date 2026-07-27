import { useRef, useState } from "react";

interface Props {
  onImageSelect: (file: File) => void;
}

const UploadBox = ({ onImageSelect }: Props) => {
  const inputRef = useRef<HTMLInputElement | null>(null);
  const [isDragging, setIsDragging] = useState(false);

  const handleFile = (file: File) => {
    if (!file.type.startsWith("image/")) {
      alert("Please upload an image file");
      return;
    }
    onImageSelect(file);
  };

  const handleDrop = (e: React.DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    setIsDragging(false);

    const file = e.dataTransfer.files[0];
    if (file) handleFile(file);
  };

  return (
    <div
      className={`border-2 border-dashed p-10 rounded-xl text-center cursor-pointer transition
      ${isDragging ? "border-blue-500 bg-blue-50" : "border-gray-400"}`}
      onClick={() => inputRef.current?.click()}
      onDragOver={(e) => {
        e.preventDefault();
        setIsDragging(true);
      }}
      onDragLeave={() => setIsDragging(false)}
      onDrop={handleDrop}
    >
      <input
        ref={inputRef}
        type="file"
        hidden
        accept="image/*"
        onChange={(e) => {
          const file = e.target.files?.[0];
          if (file) handleFile(file);
        }}
      />

      <p className="text-lg font-medium">
        Drag & drop your image here
      </p>
      <p className="text-sm text-gray-500 mt-2">
        or click to upload
      </p>
    </div>
  );
};

export default UploadBox;