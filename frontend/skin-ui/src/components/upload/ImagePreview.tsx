interface Props {
  imageUrl: string;
}

const ImagePreview = ({ imageUrl }: Props) => {
  return (
    <div className="mt-6 flex justify-center">
      <img
        src={imageUrl}
        alt="uploaded"
        className="w-72 h-72 object-cover rounded-xl shadow-lg"
      />
    </div>
  );
};

export default ImagePreview;