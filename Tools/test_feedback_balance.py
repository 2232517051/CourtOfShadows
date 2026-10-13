"""Execute current crisis functions, enumerating every d10 face and both childhood gates."""
import ast
import re
import textwrap
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]

def crisis_runtime():
    source = (ROOT / 'game/crisis.rpy').read_text(encoding='utf-8')
    block = source.split('init python:\n', 1)[1].split('transform crisis_overlay_show:', 1)[0]
    ns = {'store': SimpleNamespace(), 'persistent': SimpleNamespace(difficulty='normal')}
    exec(compile(textwrap.dedent('\n'.join(line for line in block.splitlines() if not line.startswith('#'))), 'crisis.rpy', 'exec'), ns)
    st = ns['store']
    st.max_courage = 100
    ns['change_will'] = lambda d: setattr(st, 'courage', max(0, min(100, st.courage+d)))
    ns['add_path_mark'] = lambda path: None
    ns['_crisis_random'] = SimpleNamespace(randint=lambda a,b: st.test_roll)
    return ns

class FeedbackBalanceTests(unittest.TestCase):
    def test_preview_matches_every_actual_die_face(self):
        ns = crisis_runtime(); st=ns['store']
        for mode in ('easy','normal','hard'):
            ns['persistent'].difficulty=mode
            for stat in (0,20,30,45,60,72,80,100):
                for courage in (20,59,60,79,80,100):
                    for injuries in (0,2):
                        for difficulty in (4,6,8,10):
                            st.intrigue=stat; st.courage=courage; st.crisis_injuries=injuries
                            ns['trigger_crisis']('intrigue',difficulty,'','ok','fail',failure_injury=False)
                            expected=st.crisis_success_chance; successes=0
                            for roll in range(1,11):
                                st.courage=courage; st.test_roll=roll
                                ns['resolve_crisis']()
                                successes += st.crisis_result=='success'
                            self.assertEqual(expected, successes*10, (mode,stat,courage,injuries,difficulty))

    def test_hard_one_face_penalty_and_preparation(self):
        ns=crisis_runtime(); st=ns['store']
        st.intrigue=50; st.courage=80; st.crisis_injuries=0
        ns['trigger_crisis']('intrigue',6,'','ok','fail')
        self.assertEqual(st.crisis_success_chance,80)
        ns['persistent'].difficulty='hard'
        ns['trigger_crisis']('intrigue',6,'','ok','fail')
        self.assertEqual(st.crisis_success_chance,70)
        st.dark_lily_joined=True
        ns['trigger_crisis']('intrigue',6,'','ok','fail')
        self.assertEqual(st.crisis_success_chance,80)

    def test_childhood_gates_use_real_scene_conditions(self):
        text=(ROOT/'game/chapter3_expansion.rpy').read_text(encoding='utf-8')
        def available(prefix, **state):
            expr=re.search(r'^\s*"'+re.escape(prefix)+r'[^\n]*" if (.*):$',text,re.M)[1]
            return eval(compile(ast.parse(expr,mode='eval'),'scene condition','eval'),{},state)
        self.assertTrue(available('自行查阅药典',intrigue=10,deep_mother_herb='poison'))
        self.assertFalse(available('自行查阅药典',intrigue=10,deep_mother_herb='healing'))
        self.assertTrue(available('自行查阅药典',intrigue=35,deep_mother_herb=''))
        for choice,score,want in [('study',45,True),('study',44,False),('steal',45,False),('report',45,False),('',58,True)]:
            self.assertEqual(available('谈判策略',intrigue=score,deep_forbidden_choice=choice),want)

if __name__=='__main__':
    unittest.main()
