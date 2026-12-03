"""FR : Vérifier découpe et rotation du gouvernail exporté.
EN: Check exported rudder split and rotation.
"""
import math
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


def area(points):
    return abs(sum(a[0]*b[2]-b[0]*a[2]
                   for a,b in zip(points,points[1:]+points[:1])))/2


class RudderGeometryTests(unittest.TestCase):
    def test_split_retains_neutral_outline_area(self):
        _, objects = read_mesh(ROOT/'src/SW233/Models/sw233.ac')
        outline=[(6.36,0,.18),(7.13,0,1.64),(7.72,0,1.61),
                 (7.70,0,.20),(7.60,0,.075)]
        faces=[f for n in ('derive','gouvernail-direction') for _,f in objects[n]]
        self.assertAlmostEqual(sum(area(f) for f in faces),area(outline),delta=.00002)
        self.assertTrue(all(abs(p[1])<1e-8 for f in faces for p in f))
        self.assertEqual(len(objects['derive']),1)
        self.assertEqual(len(objects['gouvernail-direction']),2)

    def test_axis_is_shared_edge_and_positive_travel_moves_right(self):
        _,objects=read_mesh(ROOT/'src/SW233/Models/sw233.ac')
        root=ET.parse(ROOT/'src/SW233/Models/sw233-model.xml')
        a=next(a for a in root.findall('animation')
               if a.findtext('type')=='rotate'
               and a.findtext('object-name')=='gouvernail-direction')
        self.assertEqual(a.findtext('property'),'fdm/jsbsim/fcs/rudder-pos-rad')
        self.assertAlmostEqual(float(a.findtext('factor')),180/math.pi)
        c=tuple(float(a.findtext('center/'+k+'-m')) for k in 'xyz')
        u=tuple(float(a.findtext('axis/'+k)) for k in 'xyz')
        length=math.sqrt(sum(v*v for v in u))
        u=tuple(v/length for v in u)
        fixed={p for _,f in objects['derive'] for p in f}
        moving={p for _,f in objects['gouvernail-direction'] for p in f}
        on_axis=[]
        for p in fixed & moving:
            v=tuple(p[i]-c[i] for i in range(3))
            cross=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
            if math.sqrt(sum(x*x for x in cross))<.00002:
                on_axis.append(p)
        self.assertEqual(len(on_axis),2)
        # FR : Le bord de fuite doit aller à droite pour une déflexion positive.
        # EN: The trailing edge must move right for positive deflection.
        p=(7.70,0,.20)
        v=tuple(p[i]-c[i] for i in range(3))
        right=(u[2]*v[0]-u[0]*v[2])*math.sin(.35)
        self.assertGreater(right,.15)

    def test_original_material_marks_only_moving_surface_blue(self):
        _,objects=read_mesh(ROOT/'src/SW233/Models/sw233.ac')
        self.assertTrue(all(m==14 for m,_ in objects['gouvernail-direction']))
        self.assertTrue(all(m==0 for m,_ in objects['derive']))
