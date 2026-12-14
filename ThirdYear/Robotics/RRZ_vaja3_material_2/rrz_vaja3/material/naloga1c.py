import numpy as np
import matplotlib.pyplot as plt
from stanford_mainpulator import antropomorphic_manipulator, stanford_manipulator
from utils.utils import show_coordinate_system



def draw_robot(ax, matrices, lim):
    result = [np.array([0, 0, 0])]

    for calculated in matrices:
        result.append((calculated @ np.array([0, 0, 0, 1]))[:3])
        
    pts = np.array(result)
    print(pts)


    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_zlim(0, lim)
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')

    show_coordinate_system(ax, np.eye(4), scale = 1.5)
    for matrix in matrices:
        show_coordinate_system(ax, matrix, scale = 1.5)

    ax.plot(pts[:, 0], pts[:, 1], pts[:, 2], marker='o')
    ax.scatter(pts[:, 0], pts[:, 1], pts[:, 2], color='red')



if __name__ == '__main__':
    fig = plt.figure(figsize=(12, 6))
    ax1 = fig.add_subplot(121, projection='3d')
    ax2 = fig.add_subplot(122, projection='3d')

    draw_robot(ax1, antropomorphic_manipulator([0, 0, 0]), lim=9)
    draw_robot(ax2, stanford_manipulator([np.pi/6, np.pi/6, 1]), lim=12)

    plt.show()