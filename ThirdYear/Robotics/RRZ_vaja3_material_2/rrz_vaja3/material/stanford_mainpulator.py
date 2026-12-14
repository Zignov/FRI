from utils.utils import dh_transform
import numpy as np

def _chain(rows):
    T = np.eye(4) #Identity matrix
    matrices = []

    for a, alpha, d, theta in rows:
        T = T @ dh_transform(a, alpha, d, theta)
        matrices.append(T)

    return matrices


def stanford_manipulator(q):
    q1, q2, q3 = q
    L1, L2, L3 = 5, 5, 2

    return _chain([
        (0, -np.pi/2,    L1,     q1),
        (0,  np.pi/2,    L2,     q2),
        (0,    0,     L3 + q3,    0),
    ])


def antropomorphic_manipulator(q):
    q1, q2, q3 = q
    L1, L2, L3 = 3, 3, 3

    return _chain([
        (0,  np.pi/2,    L1,    q1),
        (L2,     0,       0,     q2),
        (L3,     0,       0,     q3),
    ])


#Ts = antropomorphic_manipulator([0,0,0])

#for T in Ts:
#    print(T[:3, 3])