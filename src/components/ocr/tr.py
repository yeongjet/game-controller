import re
import numpy as np
from tr import CRNN
from PIL.ImageFile import ImageFile

crnn = CRNN()

class Tr:
    @classmethod
    def recognize(cls, image: ImageFile):
        chars, scores = crnn.run(np.array(image.convert("L")))
        return re.sub(r"\s+", "", "".join(chars)).strip()
