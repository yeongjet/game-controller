from ultralytics import YOLO
from utils.sundry import join_path
import logging

logger = logging.getLogger(__name__)

model = YOLO(join_path(__file__, "model.pt"))

passing_score = 0.85

class Yolo:
    @classmethod
    def detect(_cls, image) -> list[tuple[str, tuple[float, float, float, float], float]]:
        logger.info("detect() calling")
        result =  model(image, verbose=False)[0]
        #result.show()
        # return
        labels = [result.names[cls.item()] for cls in result.boxes.cls.int()]
        logger.debug("detect() - result.boxes: %s labels: %s", result.boxes, labels)
        logger.info("detect() done")
        return [(label, tuple(map(int, frame.tolist())) , round(score.item(), 2)) for frame, score, label in zip(result.boxes.xyxy, result.boxes.conf, labels) if round(score.item(), 2) > passing_score]
