import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

from naloga1c import draw_robot
from stanford_mainpulator import antropomorphic_manipulator, stanford_manipulator


def slider_view(robot_fn, joints, lim, name):


    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection='3d')
    fig.subplots_adjust(bottom=0.25) #space for sliders at the bottom

    #one slider per joint
    sliders = []
    for i in range(len(joints)):
        label = joints[i][0]
        minimum = joints[i][1]
        maximum = joints[i][2]
        start = joints[i][3]
        is_angle = joints[i][4]

        bottom = 0.15 - i * 0.05
        slider_ax = fig.add_axes((0.2, bottom, 0.6, 0.03))

        if is_angle:
            value_format = '%0.0f°'     # show angles as whole degrees
        else:
            value_format = '%0.2f'      # show lengths with 2 decimals

        slider = Slider(slider_ax, label, minimum, maximum,
                        valinit=start, valfmt=value_format)
        sliders.append(slider)


    def update(_=None):

        q = []
        for i in range(len(sliders)):
            value = sliders[i].val
            is_angle = joints[i][4]

            if is_angle:
                q.append(np.deg2rad(value))   # Degrees to radians
            else:
                q.append(value)               # Length

        #Use the inputed function
        matrices = robot_fn(q)

        #Final position (origin * last matrix)
        tip_matrix = matrices[-1]
        tip = (tip_matrix @ np.array([0, 0, 0, 1]))[:3]

        # 4. redraw
        ax.cla()                              # erase
        draw_robot(ax, matrices, lim)
        ax.set_title(f'{name} | tip = ({tip[0]:.2f}, {tip[1]:.2f}, {tip[2]:.2f})')
        fig.canvas.draw_idle()                # refresh


    for slider in sliders:
        slider.on_changed(update)

    update()

    return sliders


if __name__ == '__main__':
    # (label, min, max, start, is_angle)
    antropomorphic_joints = [
        ('joint 1', -180, 180, 0, True),
        ('joint 2', -180, 180, 0, True),
        ('joint 3', -180, 180, 0, True),
    ]

    stanford_joints = [
        ('joint 1 (θ1)', -180, 180, 0, True),
        ('joint 2 (θ2)', -180, 180, 0, True),
        ('joint 3 (d3)', 0, 5, 1, False),     # prismatic: a length, not an angle
    ]

    antropomorphic_sliders = slider_view(antropomorphic_manipulator,
                                         antropomorphic_joints,
                                         lim=9, name='Antropomorfni')

    stanford_sliders = slider_view(stanford_manipulator,
                                   stanford_joints,
                                   lim=13, name='Stanford')

    plt.show()
