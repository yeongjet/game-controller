import os
import random
from PIL import ImageDraw

def join_path(file_path: str, path: str) -> str:
    return os.path.join(os.path.dirname(os.path.abspath(file_path)), path)

def get_class_vars(cls):
    return {
        name: value for name, value in vars(cls).items() 
        if not name.startswith('_')
        and not isinstance(value, classmethod)
        and not callable(value)
    }

def get_project_root() -> str:
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def draw_box(image, box, label, score, color="red", width=3):
    draw = ImageDraw.Draw(image)
    x1, y1, x2, y2 = box
    draw.rectangle([x1, y1, x2, y2], outline=color, width=width)
    text = f"{label} {score:.2f}"

def draw_point(image, x, y, color="green", radius=10):
    d = ImageDraw.Draw(image)
    d.ellipse([x - radius, y - radius, x + radius, y + radius], fill=color, outline=color)

def get_random_point_in_box(box, padding = 20):
    x1, y1, x2, y2 = box
    inner_x1 = x1 + padding
    inner_y1 = y1 + padding
    inner_x2 = x2 - padding
    inner_y2 = y2 - padding
    if inner_x1 >= inner_x2 or inner_y1 >= inner_y2:
        target_x = (x1 + x2) // 2
        target_y = (y1 + y2) // 2
    else:
        target_x = random.randint(inner_x1, inner_x2)
        target_y = random.randint(inner_y1, inner_y2)
    return (target_x, target_y)