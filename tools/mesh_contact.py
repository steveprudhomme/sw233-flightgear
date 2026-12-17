"""FR : Chercher des contacts sur les triangles exportés, sans règle de construction.
EN: Find contacts on exported triangles, without construction rules.
"""
import numpy as np


def triangles(faces):
    """FR : Découper chaque face en éventail, comme le rendu du maillage.
    EN: Split each face into a fan, as in mesh rendering.
    """
    return np.array([[face[0], face[i], face[i+1]]
                     for _, face in faces for i in range(1, len(face)-1)], dtype=float)


class Solid:
    """FR : Classer un point par trois rayons ; les surfaces doivent être fermées.
    EN: Classify a point with three rays; surfaces must be closed.
    """
    def __init__(self, mesh, tolerance=2e-5):
        self.mesh = np.asarray(mesh, dtype=float)
        self.tolerance = tolerance
        self.low = self.mesh.min(axis=(0, 1))
        self.high = self.mesh.max(axis=(0, 1))
        self.rays = []
        for x, y, z in ((1, 2, 0), (2, 0, 1), (0, 1, 2)):
            a = self.mesh[:, 0]
            e, f = self.mesh[:, 1]-a, self.mesh[:, 2]-a
            det = e[:, x]*f[:, y]-e[:, y]*f[:, x]
            keep = abs(det) > 1e-12
            self.rays.append((x, y, z, a[keep], e[keep], f[keep], det[keep]))

    def classify(self, point):
        """FR : Retourner outside, inside, boundary ou ambiguous.
        EN: Return outside, inside, boundary or ambiguous.
        """
        point = np.asarray(point)
        if np.any(point < self.low-self.tolerance) or np.any(point > self.high+self.tolerance):
            return 'outside'
        states = []
        for x, y, z, a, e, f, det in self.rays:
            q = point-a
            u = (q[:, x]*f[:, y]-q[:, y]*f[:, x])/det
            v = (e[:, x]*q[:, y]-e[:, y]*q[:, x])/det
            hit = (u >= -1e-10) & (v >= -1e-10) & (u+v <= 1+1e-10)
            distances = (a[:, z]+u*e[:, z]+v*f[:, z]-point[z])[hit]
            signs = np.sign(det[hit])
            if np.any(abs(distances) <= self.tolerance):
                return 'boundary'
            # FR : Fusionner les triangles d'une face ; annuler les cloisons opposées.
            # EN: Merge triangles of one face; cancel opposite internal caps.
            clusters = {}
            for distance, sign in zip(distances, signs):
                if distance > self.tolerance:
                    key = round(float(distance), 8)
                    clusters.setdefault(key, set()).add(int(sign))
            winding = sum(sum(signs) for signs in clusters.values())
            states.append(winding != 0)
        if all(states):
            return 'inside'
        if any(states):
            return 'ambiguous'
        return 'outside'


def segment_crosses_triangle(start, end, triangle, tolerance=2e-5):
    """FR : Chercher une traversée franche ; exclure le seul contact sur le plan.
    EN: Find a proper crossing; exclude contact only on the plane.
    """
    a, b, c = triangle
    normal = np.cross(b-a, c-a)
    length = np.linalg.norm(normal)
    if length < 1e-12:
        return None
    normal /= length
    first, last = (start-a)@normal, (end-a)@normal
    if not ((first > tolerance and last < -tolerance)
            or (last > tolerance and first < -tolerance)):
        return None
    point = start+(end-start)*first/(first-last)
    e, f, q = b-a, c-a, point-a
    ee, ef, ff = e@e, e@f, f@f
    determinant = ee*ff-ef*ef
    if determinant < 1e-20:
        return None
    u, v = (ff*(q@e)-ef*(q@f))/determinant, (ee*(q@f)-ef*(q@e))/determinant
    return point if u >= -1e-9 and v >= -1e-9 and u+v <= 1+1e-9 else None


def crossing(first, second, tolerance=2e-5):
    """FR : Tester les arêtes des deux triangles, dans les deux sens.
    EN: Test edges of both triangles, in both directions.
    """
    for source, target in ((first, second), (second, first)):
        for a, b in zip(source, np.roll(source, -1, axis=0)):
            point = segment_crosses_triangle(a, b, target, tolerance)
            if point is not None:
                return point
    return None
