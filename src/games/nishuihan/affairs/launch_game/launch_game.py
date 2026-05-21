from utils.helper import draw_box, draw_point, get_project_root, get_random_point_in_box
from components.devices.mouse import mouse
from ultralytics import YOLO
from os import path
from components.devices.screen import nishuihan_screen

passing_score = 0.9
start_game_button_model = YOLO(path.join(get_project_root(), "models/launch_game/start_game_button.pt"))

def detect_start_game_button(screenshot):
    result = start_game_button_model(screenshot)[0]
    labels = [result.names[cls.item()] for cls in result.boxes.cls.int()]
    return [(label, tuple(map(int, frame.tolist())) , round(score.item(), 2)) for frame, score, label in zip(result.boxes.xyxy, result.boxes.conf, labels) if round(score.item(), 2) > passing_score]

def execute():
    (screenshot, (mouse_x, mouse_y)) = nishuihan_screen.capture()
    screenshot.save(path.join(get_project_root(), "screenshot.png"))
    (label, box, score) = detect_start_game_button(screenshot)[0]
    if label != "start_game_button":
        raise Exception("start_game_button not found")
    mouse.set_coord((mouse_x, mouse_y))
    print(box)
    draw_box(screenshot, box, label, score)
    screenshot.save(path.join(get_project_root(), "screenshot2.png"))

    (target_x, target_y) = get_random_point_in_box(box)
    draw_point(screenshot, target_x, target_y)  # 绿色圆点
    screenshot.save(path.join(get_project_root(), "screenshot_with_box_point.png"))
    mouse.move_to((target_x, target_y))
