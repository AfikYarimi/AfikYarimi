import cv2
import random
import matplotlib.pyplot as plt
from scipy.spatial import Voronoi, voronoi_plot_2d
from PIL import Image, ImageDraw


class ColoredPoint:
    def __init__(self, img_height, img_width):
        self._img_height, self._img_width = img_height, img_width
        self.coordinates = (random.randint(0, int(img_width)), random.randint(0, int(img_height)))
        self.color = (random.randint(0, 256),  random.randint(0, 256), random.randint(0, 256))


class VoronoiImage:
    def __init__(self, num_points, img_shape, background_color=(0, 0, 0)):
        self._img_height, self._img_width, *_ = img_shape
        self.points = [ColoredPoint(self._img_height, self._img_width) for _ in range(num_points)]
        self._background_color = background_color
        self.image = self.draw()
        self.fit_score = self.fitness_score()

    def draw(self):
        image = Image.new("RGBA", (self._img_width, self._img_height))
        draw = ImageDraw.Draw(image)
        draw.polygon([(0, 0), (0, self._img_width), (self._img_height, self._img_width), (self._img_height, 0)], fill=self._background_color)
        vor_pts = [p.coordinates for p in self.points]
        vor = Voronoi(vor_pts, qhull_options="Qc")
        for point, region_idx in zip(self.points, vor.point_region):
            polygon = []
            draw = True
            for vertex_idx in vor.regions[region_idx]:
                if vertex_idx == -1:
                    draw = False
                i, j = vor.vertices[vertex_idx]
                polygon.append((i, j))
            if draw:
                new_polygon = Image.new("RGBA", (self._img_width, self._img_height))
                pdraw = ImageDraw.Draw(new_polygon)
                pdraw.polygon(polygon, fill=point.color)
                image = Image.alpha_composite(image, new_polygon)
        return image

    def fitness_score(self):
        pass

def get_image(file_name):
    image_bgr = cv2.imread(file_name)
    image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
    return image_rgb

def main():
    file_name = 'girl_with_pearl_earring.jpg'
    image = get_image(file_name)
    num_vor_pts = 250
    vor_img = VoronoiImage(num_vor_pts, image.shape)
    plt.imshow(vor_img.image)
    plt.show()

if __name__ == '__main__':
    main()