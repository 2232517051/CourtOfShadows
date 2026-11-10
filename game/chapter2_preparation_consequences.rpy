default ch2_preparation_strategy = ""

init python:
    def ch2_can_research_lords():
        return store.intrigue >= 25 or store.ch1_exp_study_secret == "read_all"

    def ch2_has_ambush_warning():
        return (store.ch2_preparation_strategy == "guard" or store.intrigue >= 45 or
                (store.rel_elena >= 15 and store.spy_network))

    def ch2_can_discuss_wine():
        # This is an offer to supply samples, not a purchase. Research supplies
        # the commercial background otherwise represented by wealth.
        return store.wealth >= 50 or store.ch2_preparation_strategy == "research"

    def ch3_can_offer_church_oath():
        # The prior public request for church protection opens this approach;
        # the existing faith crisis still decides whether the oath persuades.
        return store.faith >= 50 or store.ch2_preparation_strategy == "church"
