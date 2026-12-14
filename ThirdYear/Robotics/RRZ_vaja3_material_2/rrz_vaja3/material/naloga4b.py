import numpy as np
import matplotlib.pyplot as plt
from utils.utils import generate_figure_8, ik_newton_dh
from itertools import product


antropomorphic_params = [
    {"joint_type": "R",
     "a": 0.0,
     "alpha": np.pi/2,
     "d": 3.0,
     "theta_offset": 0.0},
    
    
    {"joint_type": "R",
     "a": 3.0,
     "alpha": 0.0,
     "d": 0.0,
     "theta_offset": 0.0},
    
    
    {"joint_type": "R",
     "a": 3.0,
     "alpha": 0.0,
     "d": 0.0,
     "theta_offset": 0.0},
]


stanford_params = [
    {"joint_type": "R",
    "a": 0.0,
    "alpha": -np.pi/2,
    "d": 5.0,
    "theta_offset": 0.0},


    {"joint_type": "R",
    "a": 0.0,
    "alpha": np.pi/2,
    "d": 5.0,
    "theta_offset": 0.0},


    {"joint_type": "P",
    "a": 0.0,
    "alpha":  0.0,
    "d_offset": 2.0,
    "theta_offset": 0.0},
]

#Generate figure 8 points, scale up, move from center
points = generate_figure_8().T * 2 + np.array([4,0,4])

'''
#A Antropomorphic_params
q0 = np.array([1, 2, 1])

iterations = []
errors = []

for target in points:

    q, success, iteration, error = ik_newton_dh(target, q0, antropomorphic_params)
    
    errors.append(error)
    iterations.append(iteration)

print("mode A (antropomorphic): mean iterations", np.mean(iterations), "max error", np.max(errors))


#B Antropomorphic_params
q0 = [np.array([1, 2, 1])]

iterations = []
errors = []

for target in points:

    q, success, iteration, error = ik_newton_dh(target, q0[-1], antropomorphic_params)
    
    q0.append(q)
    errors.append(error)
    iterations.append(iteration)

print("mode B (antropomorphic): mean iterations", np.mean(iterations), "max error", np.max(errors))


#Generate figure 8 points, scale up, move from center
points = generate_figure_8().T * 2
points = points[:, [1, 0, 2]]           # reorder columns: (y, x, z) -> figure-eight now in x–z
points = points + np.array([0, 5, 9])

#A Stanford
q0 = np.array([1, 2, 1])

iterations = []
errors = []

for target in points:

    q, success, iteration, error = ik_newton_dh(target, q0, stanford_params)
    
    errors.append(error)
    iterations.append(iteration)

print("mode A (Stanford): mean iterations", np.mean(iterations), "max error", np.max(errors))


#B Stanford
q0 = [np.array([1, 2, 1])]

iterations = []
errors = []

for target in points:

    q, success, iteration, error = ik_newton_dh(target, q0[-1], stanford_params)
    
    q0.append(q)
    errors.append(error)
    iterations.append(iteration)

print("mode B (Stanford): mean iterations", np.mean(iterations), "max error", np.max(errors))
'''




def run_ik(points, params, q0, use_previous):
    iterations = []
    errors = []
    solutions = []
    
    for target in points:
        q, success, iteration, error = ik_newton_dh(target, q0[-1], params)
    
        if use_previous:
            q0.append(q)
        
        solutions.append(q)
        errors.append(error)
        iterations.append(iteration)
    
    return solutions, iterations, errors



def count_jumps(solutions, params):
    solutions = np.array(solutions)
    for j in range (len(params)):
        if params[j]["joint_type"] == "R":
            #Wrap around
            solutions[:, j] = (solutions[:, j] + np.pi) % (2 *  np.pi) - np.pi
        
    jumps = np.linalg.norm(np.diff(solutions, axis=0), axis=1)
    return jumps
    

points_antro = generate_figure_8().T * 2 + np.array([4, 0, 4])
#obrnjeno
points_stanford = generate_figure_8().T * 2
points_stanford = points_stanford[:, [1, 0, 2]] + np.array([0, 5, 9])


robots = [
    ("Antropomorphic", points_antro,    antropomorphic_params),
    ("Stanford",       points_stanford, stanford_params),
]

#Table:
print(f"{'robot':<16}{'mode':<6}{'mean iter':>10}{'max error':>12}{'jumps>1':>9}")

for (name, points, params), use_previous in product(robots, [False, True]):
    solutions, iterations, errors = run_ik(points, params, [np.array([1, 2, 1])], use_previous)
    jumps = count_jumps(solutions, params)
    mode = "B" if use_previous else "A"
    print(f"{name:<16}{mode:<6}{np.mean(iterations):>10.2f}{np.max(errors):>12.2e}{np.sum(jumps > 1):>9}")




ax = plt.figure().add_subplot(projection='3d')
ax.plot(points[:,0], points[:,1], points[:,2])
plt.show()
