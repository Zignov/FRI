"""Interactive kinematic view of the SO-101 arm."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.widgets import Slider

from visualization import RobotArtists, load_chain, set_line_points, style_axes


def sliders():
    #Create target (in m)
    p = np.array([0.1, -0.2, 0.05])
    chain = load_chain()
    joints = chain.links[1:]
    angles = np.zeros(len(chain.links))

    fig = plt.figure(figsize=(10, 8), facecolor="#f7f9fc")
    ax = fig.add_subplot(111, projection="3d")
    fig.subplots_adjust(left=0.04, right=0.96, top=0.94, bottom=0.36)
    style_axes(ax, "SO-101  |  joint motion", (-0.09, 0.41),
               (-0.25, 0.25), (-0.04, 0.46))
    robot = RobotArtists(ax)
    
    #copied from SO-101_IK
    target_marker, = ax.plot([], [], [], color="#bc4785", marker="x",
                         markersize=11, markeredgewidth=2.5, ls="None",
                         label="target")
    
    #copied from SO-101_IK
    error_line, = ax.plot([], [], [], color="#bc4785", lw=1.5,
                           ls=":", alpha=0.65)


    #Visualization
    set_line_points(target_marker, p[None, :])
    
    def update(_=None):
        angles[1:] = np.deg2rad([slider.val for slider in controls])
        
        #Draw line, get the tip
        tip = robot.update(chain, angles)
        #line tip -> target
        set_line_points(error_line, np.vstack((tip, p)))
        
        #distance
        distance_mm = np.linalg.norm(p - tip) * 1000
        ax.set_title(f"SO-101  |  distance to target: {distance_mm:.1f} mm")
        
        fig.canvas.draw_idle()
        
        

    controls = []
    for i, joint in enumerate(joints):
        bottom = 0.045 + (len(joints) - 1 - i) * 0.047
        slider_ax = fig.add_axes((0.21, bottom, 0.64, 0.026), facecolor="#eaf0f7")
        lower, upper = np.rad2deg(joint.bounds)
        control = Slider(slider_ax, joint.name.replace("_", " "), lower, upper,
                         valinit=0, valfmt="%0.0f°", color="#2777a8")
        control.on_changed(update)
        controls.append(control)

    update()
    plt.show()


if __name__ == "__main__":
    sliders()
    
    
'''
target p, all joints start at 0

1. AIM: turn shoulder_pan until the arm points toward p
        (seen from above, the arm lies on the line base -> p)

2. REACH: repeat until distance < tolerance (or no more improvement):
       for each joint, from shoulder_lift toward the wrist:
           move the joint a small step in one direction
           if the distance got smaller:
                keep going that way
           else:
                try the other direction
                
           stop when neither direction makes it smaller
           
       (next pass: go through the joints again,
        because changing a later joint changes what's best for an earlier one)
'''
