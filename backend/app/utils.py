from torchvision import transforms

from PIL import Image


# IMAGE TRANSFORMATION PIPELINE

transform = transforms.Compose([

    transforms.Resize((224, 224)),

    transforms.ToTensor(),

])



# IMAGE PREPARATION FUNCTION


def prepare_image(file):

    image = Image.open(file).convert("RGB")

    image = transform(image)

    image = image.unsqueeze(0)

    return image