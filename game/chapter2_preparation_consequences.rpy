default ch2_preparation_strategy = ""

init python:
    def ch2_can_research_lords():
        return store.intrigue >= 25 or store.ch1_exp_study_secret == "read_all"

    def ch2_has_ambush_warning():
        return (store.ch2_preparation_strategy == "guard" or store.intrigue >= 45 or
                (store.rel_elena >= 15 and store.spy_network))
