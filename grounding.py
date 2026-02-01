import cv2
import numpy as np


class GroundingFinding:
    def __init__(self, desktop_image_path, template_image_path, threshold=0.3):
        self.desktop_image_path = desktop_image_path
        self.template_image_path = template_image_path
        self.threshold = threshold

    def find_template(self):
        desktop_image = cv2.imread(self.desktop_image_path)

        if desktop_image is None:
            print(f"Error: Could not load desktop image from {self.desktop_image_path}")
            return None
        template_image = cv2.imread(self.template_image_path)
        if template_image is None:
            print(
                f"Error: Could not load template image from {self.template_image_path}"
            )
            return None

        result = cv2.matchTemplate(desktop_image, template_image, cv2.TM_CCOEFF_NORMED)

        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

        if max_val < self.threshold:
            print(f"Template not found: max_val={max_val}, threshold={self.threshold}")
            return None

        template_height, template_width = template_image.shape[:2]

        center_x = max_loc[0] + template_width // 2
        center_y = max_loc[1] + template_height // 2

        return center_x, center_y
