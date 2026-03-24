import numpy as np
import cv2
import random
import matplotlib.pyplot as plt
from scipy.spatial import Voronoi, voronoi_plot_2d
from PIL import Image, ImageDraw

class ColorPoint:
    def __init__(self, img_height, img_width):
        self.img_height = img_height
        self.img_width = img_width
        self.coordinates = (random.randint(0, img_width-1), random.randint(0, img_height-1))
        self.color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)) # RGB

    def mutate(self, color_mutate=30, shift_mutate=30):
        mutate_type = random.choice(['shift', 'color'])
        if mutate_type == 'shift':
            width = self.coordinates[0] + random.randint(-shift_mutate, shift_mutate)
            height = self.coordinates[1] + random.randint(-shift_mutate, shift_mutate)
            self.coordinates = (min(max(0,width), self.img_width-1), min(max(0,height), self.img_height-1))
            # self.coordinates = (width, height)
        else:
            r = self.color[0] + random.randint(-color_mutate, color_mutate)
            g = self.color[1] + random.randint(-color_mutate, color_mutate)
            b = self.color[2] + random.randint(-color_mutate, color_mutate)
            self.color = (r, g, b)
            self.color = tuple(min(max(0,c), 255) for c in self.color)


class VoronoiPainting:
    def __init__(self, num_points, target_image, background_color=(0, 0, 0)):
        self._height, self._width, *_ = target_image.shape
        self.points = [ColorPoint(self._height, self._width) for _ in range(num_points)]
        self._background_color = background_color
        self.target_image = target_image
        self.fit_score = self.fitness_score()

    def mutate_points(self, rate=0.05):
        num_points = len(self.points)
        total_mutations = int(rate * num_points)
        random_indices = random.sample(range(0, num_points), total_mutations)
        for i in range(total_mutations):
            index = random_indices[i]
            self.points[index].mutate()
            self.fit_score = self.fitness_score()

    def draw(self, scale=1):
        image = Image.new("RGBA", (self._width * scale, self._height * scale))
        draw = ImageDraw.Draw(image)
        # if not hasattr(self, '_background_color'):
        #     self._background_color = (0, 0, 0)
        draw.polygon([(0, 0), (0, self._height * scale), (self._width * scale, self._height * scale), (self._height * scale, 0)], fill=self._background_color)
        vor = Voronoi([p.coordinates for p in self.points], qhull_options="Qc")
        for point, region_idx in zip(self.points, vor.point_region):
            polygon = []
            draw = True
            for vertex_idx in vor.regions[region_idx]:
                if vertex_idx == -1:
                    draw = False
                i, j = vor.vertices[vertex_idx]
                polygon.append((i*scale, j*scale))
            if draw:
                new_polygon = Image.new("RGBA", (self._width * scale, self._height * scale))
                pdraw = ImageDraw.Draw(new_polygon)
                pdraw.polygon(polygon, fill=point.color)
                image = Image.alpha_composite(image, new_polygon)
        return image

    def fitness_score(self):
        score = 0
        for point in self.points:
            coordinates = point.coordinates
            for i in range(3):
                score += abs(point.color[i] - int(self.target_image[coordinates[1], coordinates[0], i]))
        return score

def crossover(parents, target_img, num_vor_points):
    p1, p2 = parents
    child1 = VoronoiPainting(num_vor_points, target_img)
    child2 = VoronoiPainting(num_vor_points, target_img)
    # deep copies
    half = len(p1.points) // 2
    child1.points = [p for p in p1.points[:half] + p2.points[half:]]
    child2.points = [p for p in p2.points[:half] + p1.points[half:]]
    child1.fit_score = child1.fitness_score()
    child2.fit_score = child2.fitness_score()
    return [child1, child2]

def gen_init_population(counts, target_img, num_vor_points):
    population = []
    for _ in range(counts):
        population.append(VoronoiPainting(num_vor_points, target_img))
    return population

def selection(population):
    population.sort(key=lambda chrom: chrom.fit_score)
    parents = population[0:int(len(population)/2)]
    random.shuffle(population)
    return parents

def next_gen(population, num_vor_points):
    reproduction_rate = 0.5
    crossover_rate = 0.5
    mutate_rate = 0.15
    next_gen = []
    target_img = population[0].target_image
    parents = selection(population)
    parents_len = len(parents)
    while len(next_gen) <= len(population):
        children = []
        for i in range(int(parents_len/2)):
            # print(i)
            current_parents = [parents[i], parents[i + int((parents_len/2))]]
            if random.random() <= reproduction_rate:
                children.extend(current_parents)
            else:
                if random.random() <= crossover_rate:
                    children.extend(crossover(current_parents, target_img, num_vor_points))
                if len(children) != 0:
                    for child in children:
                            if random.random() <= mutate_rate:
                                child.mutate_points()
            next_gen.extend(children)
    return next_gen[:len(population)]

def get_image(file_name):
    image_bgr = cv2.imread(file_name)
    image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
    return image_rgb

def recreate_image_vor(target_image):
    num_vor_points = 250
    population = gen_init_population(50, target_image, num_vor_points)
    paint_image = population[0].draw()
    plt.imshow(paint_image)
    plt.show()
    for _ in range(500):
        population = next_gen(population, num_vor_points)
        if _ % 100 == 0:
            paint_image = population[0].draw()
            plt.imshow(paint_image)
            plt.show()
        print(_)
    # population = sorted(population, key=lambda chrom: chrom.fitness)
    population.sort(key=lambda chrom: chrom.fit_score)
    paint_image = population[0].draw()
    plt.imshow(paint_image)
    plt.show()
    a = 5

def main():
    file_name = 'girl_with_pearl_earring.jpg'
    image = get_image(file_name)
    recreate_image_vor(image)


if __name__ == '__main__':
    main()



# vor_paint = VoronoiPainting(500, image)
# paint_image = vor_paint.draw()
# plt.imshow(paint_image)
# plt.show()
# a = 5
# def plot_voronoi(vor):
#     fig = voronoi_plot_2d(vor, show_vertices=True, line_colors='Black', line_width=2, line_alpha=0.6, point_size=2)
#     plt.title('Voronoi Diagram')
#     plt.xlabel('X-axis')
#     plt.ylabel('Y-axis')
#     plt.show()
#
# def main():
#     file_name = 'girl_with_pearl_earring.jpg'
#     points = [(random.randint(0, 500), random.randint(0, 500)) for _ in range(200)]
#     vor = Voronoi(points)
#     image = get_image(file_name)
#     height, width, *_ = image.shape
#     plt.imshow(image)
#     plt.show()
#     a = 5

