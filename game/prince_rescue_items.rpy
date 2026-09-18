## Supplies carried into the capital can cover the rescued party's departure.
default ch4_rescue_smoke_used = False

init python:
    def use_prince_rescue_smoke():
        if store.combat_active or store.ch4_rescue_smoke_used:
            return False
        if not remove_item("smoke_bomb", 1):
            return False
        store.ch4_rescue_smoke_used = True
        return True
