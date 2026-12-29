"""FR : Vérifier les forces de traction réellement utilisées par JSBSim.
EN: Check the tow forces actually used by JSBSim.
"""
import unittest
import xml.etree.ElementTree as ET

from tools.glide import ROOT, aircraft


class ReleaseForceTests(unittest.TestCase):
    def test_separate_hitches_apply_and_remove_body_force(self):
        fdm = aircraft()
        fdm['ic/h-sl-ft'] = 5000
        fdm['ic/vc-kts'] = 50
        self.assertTrue(fdm.run_ic())
        for name in ('sw233-aerotow', 'sw233-winch'):
            prefix = 'external_reactions/' + name + '/'
            fdm[prefix + 'x'] = 1
            fdm[prefix + 'magnitude'] = 125
            self.assertTrue(fdm.run())
            self.assertAlmostEqual(fdm['forces/fbx-external-lbs'], 125)
            fdm[prefix + 'magnitude'] = 0
            self.assertTrue(fdm.run())
            self.assertAlmostEqual(fdm['forces/fbx-external-lbs'], 0)

    def test_both_handles_use_common_controller_and_fixed_guides(self):
        animations = ET.parse(ROOT / 'src/SW233/Models/sw233-model.xml').findall('animation')
        for seat, knob in (('front', 'boule-largage'), ('rear', 'boule-largage-arriere')):
            pick = next(a for a in animations if a.findtext('type') == 'pick'
                        and a.findtext('object-name') == knob)
            self.assertEqual(pick.findtext('action/binding/script'),
                             f'sw233_release.request("{seat}");')
            motion = next(a for a in animations if a.findtext('type') == 'translate'
                          and a.findtext('object-name') == knob)
            names = [n.text for n in motion.findall('object-name')]
            self.assertFalse(any('guide' in name or 'support' in name for name in names))
            self.assertEqual(motion.findtext('property'), f'/sim/sw233/release/{seat}-position')
