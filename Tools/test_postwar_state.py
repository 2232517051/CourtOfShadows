"""Execute actual Ren'Py helper source against a minimal store; no duplicated rules."""
from pathlib import Path
from types import SimpleNamespace
import textwrap
import itertools

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / 'game/postwar_state.rpy').read_text(encoding='utf-8')


def environment(**overrides):
    state = {}
    for line in SOURCE.splitlines():
        if line.startswith('default '):
            name, value = line[8:].split(' = ', 1)
            state[name] = eval(value)
    # Source defaults, not invented fixture defaults, for the fields we snapshot.
    for name in ('characters.rpy', 'governance.rpy'):
        for line in (ROOT / 'game' / name).read_text(encoding='utf-8').splitlines():
            if line.startswith('default ') and '.' not in line.split(' = ')[0]:
                key, val = line[8:].split(' = ', 1)
                try:
                    state.setdefault(key, eval(val))
                except (NameError, SyntaxError):
                    pass
    state.update(gold=100, changes=[])
    state.update(overrides)
    s = SimpleNamespace(**state)

    def debit(delta):
        s.gold += delta
        s.changes.append(('gold', delta))

    ns = dict(store=s, get_gold=lambda: s.gold, modify_gold=debit,
              change_health=lambda n: s.changes.append(('health', n)),
              change_infrastructure=lambda n: s.changes.append(('road', n)),
              change_prosperity=lambda n: s.changes.append(('fields', n)))
    exec(textwrap.dedent(SOURCE.split('init python:\n', 1)[1]), ns)
    return s, ns


def main():
    cases = 0
    for route, granary, famine, harsh, watch, clinic in itertools.product(
            ('iron_lord', 'shadow_king', 'holy_guardian', 'peoples_lord', 'truth', 'vassal'),
            (False, True), (False, True), (False, True), (False, True), (False, True)):
        s, n = environment(built_granary=granary, famine_prevented=famine,
                           harsh_with_refugees=harsh, built_watchtower=watch, built_clinic=clinic)
        assert n['postwar_begin'](route)
        assert not n['postwar_begin'](route)
        food = n['postwar_options']('food')
        assert ('stores' in food) == granary
        assert ('villages' in food) == (famine and not harsh)
        assert ('clinic' in n['postwar_options']('project')) == clinic
        assert not n['postwar_complete']()
        for stage, option in [('food', 'ration'), ('project', 'fields'), ('muster', 'return'),
                              ('politics', n['postwar_options']('politics')[0]),
                              ('companion', 'share'), ('relief', 'pay')]:
            assert n['postwar_choose'](stage, option)
            before = s.gold, list(s.changes)
            assert not n['postwar_choose'](stage, option)
            assert (s.gold, s.changes) == before
        assert n['postwar_seed_ready']()
        assert n['postwar_safe_delivery']() == watch
        assert n['postwar_complete']()
        assert not n['postwar_options']('relief')
        assert s.gold == 50
        cases += 1
    for contract, cost in [('monopoly', 65), ('regulated', 35), ('', 50), ('reject', 50)]:
        for money in (0, cost - 1, cost, cost + 50):
            s, n = environment(gov_merchant_outcome=contract, gold=money)
            assert n['postwar_begin']('peoples_lord')
            assert s.pw_food_cost == cost
            result = n['postwar_choose']('food', 'market')
            assert result == (money >= cost)
            assert s.gold == (money - cost if result else money)
            assert not n['postwar_choose']('bad', 'pay')
            cases += 1
    for route in ('fall', 'sea', 'borgia', '', 'bogus'):
        s, n = environment()
        assert not n['postwar_begin'](route)
        assert not s.postwar_started
        cases += 1
    for unified, granary, independence in itertools.product((False, True), repeat=3):
        s, n = environment(northern_lords_unified=unified, built_granary=granary, self_rule_declared=independence)
        n['postwar_begin']('iron_lord')
        assert ('depots' in n['postwar_options']('politics')) == (unified and granary and independence)
        cases += 1
    # Exercise every outcome, including a stale purchase after spending elsewhere.
    for route in ('iron_lord', 'shadow_king', 'holy_guardian', 'peoples_lord', 'truth', 'vassal'):
        seed, base = environment(built_granary=True, built_clinic=True, famine_prevented=True,
                                 self_rule_declared=(route=='iron_lord'), northern_lords_unified=True)
        base['postwar_begin'](route)
        for stage in ('food','project','muster','politics','companion','relief'):
            for option in base['postwar_options'](stage):
                s,n=environment(built_granary=True,built_clinic=True,famine_prevented=True,
                                self_rule_declared=(route=='iron_lord'),northern_lords_unified=True)
                n['postwar_begin'](route)
                assert n['postwar_choose'](stage,option),(route,stage,option)
                assert getattr(s,'postwar_'+stage)==option
                cases += 1
    s,n=environment(gold=100)
    n['postwar_begin']('truth')
    assert 'market' in n['postwar_options']('food')
    s.gold=0
    assert not n['postwar_choose']('food','market')
    assert not s.postwar_food and s.gold==0
    assert n['postwar_choose']('food','ration')
    cases += 1
    print(f'{cases} postwar state scenarios passed')


if __name__ == '__main__':
    main()
