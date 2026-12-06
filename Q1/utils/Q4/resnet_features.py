import numpy as np
from PIL import Image


def resnet_features(*, images: list[Image.Image]) -> np.ndarray:
	"""Penultimate layer features of a ResNet-18 pretrained on ImageNet: one row of 512 values per picture.

	images should already be 224 x 224, so that nothing is resized or cropped here.
	"""
	# Imported here, so that only the notebook that calls this function needs PyTorch
	import torch
	from torchvision.models import ResNet18_Weights, resnet18

	weights = ResNet18_Weights.IMAGENET1K_V1
	model = resnet18(weights=weights)
	model.fc = torch.nn.Identity()  # the last layer (1000 ImageNet classes) is replaced, so the layer before it is returned
	model.eval()

	# Scales and normalizes each picture as in the pretraining. The default also crops, so the sizes are set to 224
	preprocess = weights.transforms(crop_size=224, resize_size=224)
	with torch.inference_mode():
		return model(torch.stack([preprocess(image) for image in images])).numpy()
