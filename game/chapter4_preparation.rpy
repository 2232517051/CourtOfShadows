## Finish preparation before any capital-bound travel encounter can consume supplies.
default ch4_departure_prepared = False

label ch4_departure_preparation:
    if ch4_departure_prepared:
        return
    $ hide_all_chars()
    scene bg castle_exterior with dissolve
    $ play_music("audio/music/castle_calm.ogg", fadein=2.0)
    "赴王都要走五天。临行前，你把随身的兵器和药品重新清点了一遍，缺的东西还来得及在城里补齐。"
    call item_preparation("capital_departure") from _call_capital_item_preparation
    $ ch4_departure_prepared = True
    return
