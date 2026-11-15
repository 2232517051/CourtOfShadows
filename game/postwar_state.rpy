## Playable spring-to-summer settlement, before the existing ending time jumps.
## All state is save-local and rollback-managed. No persistent unlock is a prerequisite.
image bg postwar_castle = Transform("images/postwar/castle_spring.webp", size=(1280, 720), fit="cover")
image bg postwar_granary = Transform("images/postwar/granary.webp", size=(1280, 720), fit="cover")
image bg postwar_fields = Transform("images/postwar/fields.webp", size=(1280, 720), fit="cover")
image bg postwar_clinic = Transform("images/postwar/clinic.webp", size=(1280, 720), fit="cover")
default postwar_started = False
default postwar_completed = False
default postwar_route = ""
default postwar_before = {}
default postwar_food = ""
default postwar_project = ""
default postwar_muster = ""
default postwar_politics = ""
default postwar_companion = ""
default postwar_relief = ""
default postwar_phase = ""
default pw_food_cost = 50

init python:
    POSTWAR_ROUTES = ("iron_lord", "shadow_king", "holy_guardian", "peoples_lord", "truth", "vassal")

    def postwar_begin(route):
        if route not in POSTWAR_ROUTES or store.postwar_started:
            return False
        names = ("built_granary", "built_clinic", "built_watchtower", "famine_prevented",
                 "harsh_with_refugees", "gov_merchant_outcome", "ch5_pay_advance_pension",
                 "iron_battle_outcome", "iron_postwar_policy", "iron_battle_dead",
                 "iron_battle_wounded", "self_rule_declared", "northern_lords_unified",
                 "prince_pact_honored", "prince_ally", "prince_betrayed", "resist_route",
                 "dark_lily_joined", "alliance_church", "truth_declined_regency",
                 "queen_reconciled", "elena_romance", "marriage_route", "marriage_warm",
                 "rel_aldric", "rel_captain")
        store.postwar_before = {name: getattr(store, name) for name in names}
        store.postwar_route = route
        store.pw_food_cost = {"monopoly": 65, "regulated": 35}.get(store.gov_merchant_outcome, 50)
        store.postwar_started = True
        return True

    def postwar_options(stage):
        b = store.postwar_before
        if not store.postwar_started or store.postwar_completed:
            return ()
        if stage == "food":
            return tuple((["stores"] if b["built_granary"] else []) +
                         (["villages"] if b["famine_prevented"] and not b["harsh_with_refugees"] else []) +
                         (["market"] if get_gold() >= store.pw_food_cost else []) + ["ration"])
        if stage == "project":
            return ("fields", "road", "clinic") if b["built_clinic"] else ("fields", "road")
        if stage == "muster":
            return ("return", "escort")
        if stage == "politics":
            if store.postwar_route == "iron_lord":
                if b["self_rule_declared"]:
                    return ("delegates", "register", "depots") if b["northern_lords_unified"] and b["built_granary"] else ("delegates", "register")
                return ("audit", "delegate")
            return {"shadow_king": ("witness", "secret"), "holy_guardian": ("parish", "joint"),
                    "peoples_lord": ("hear", "wards"), "truth": ("appeals", "restitution"),
                    "vassal": ("petition", "installments")}[store.postwar_route]
        if stage == "companion":
            return ("share", "reserve")
        if stage == "relief":
            return ("pay", "schedule") if get_gold() >= 50 else ("schedule",)
        return ()

    def postwar_choose(stage, choice):
        # Re-entry cannot charge twice. Rejected/unsupported choices do not mutate state.
        field = "postwar_" + stage
        if stage not in ("food", "project", "muster", "politics", "companion", "relief"):
            return False
        if getattr(store, field) or choice not in postwar_options(stage):
            return False
        cost = store.pw_food_cost if stage == "food" and choice == "market" else 50 if stage == "relief" and choice == "pay" else 0
        if get_gold() < cost:
            return False
        if cost:
            modify_gold(-cost)
        setattr(store, field, choice)
        if stage == "project":
            if choice == "clinic":
                change_health(3)
            elif choice == "road":
                change_infrastructure(3)
            else:
                change_prosperity(3)
        return True

    def postwar_seed_ready():
        return store.postwar_food in ("stores", "villages") or store.postwar_project == "fields"

    def postwar_safe_delivery():
        return store.postwar_muster == "escort" or store.postwar_before.get("built_watchtower", False)

    def postwar_complete():
        if not all(getattr(store, "postwar_" + key) for key in ("food", "project", "muster", "politics", "companion", "relief")):
            return False
        store.postwar_completed = True
        store.postwar_phase = "complete"
        return True
