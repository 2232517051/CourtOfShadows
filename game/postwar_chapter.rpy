## Postwar narrative generated with local Strata IQ3_S; branching reviewed separately.


label postwar_play(route):
    if not postwar_begin(route):
        return
    $ _pw_previous_music = renpy.music.get_playing(channel="music")
    $ set_weather("clear")
    $ set_mood("calm")
    $ play_music("audio/music/castle_calm.ogg", fadein=2.0)
    scene black with dissolve
    centered "战后篇"
    scene bg council_hall with dissolve
    if route == 'iron_lord':
        $ hide_all_chars()
        "三月残阳如血，你策马穿过艾登堡完好无损的城门。城外会战的硝烟未散，战俘与盟约的裁决已尘埃落定。你步入议事厅，卸下染血的护手，指尖轻叩长桌，目光扫过满室肃穆的臣属。空气凝重，等待你的决断。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“春耕不误，安置先行。”"
        $ hide_all_chars()
        "书记官躬身呈上卷宗，声音微颤：“大人，流民涌入，春耕与口粮需统筹兼顾。若调度不当，恐难维系。”您未作答，只是静立窗前，凝视庭院里刚抽芽的柳枝。书记官继续呈上方案。"
    if route == "shadow_king":
        scene bg study with dissolve
    if route == 'shadow_king':
        $ hide_all_chars()
        "三月寒风卷着雪沫拍打窗棂，书房内烛火摇曳。你指尖轻推两份盖着红印的撤退文书，两军主帅虽已签署停战协议，但你深知和平仅是表象。桌角堆叠的村民征粮投诉如枯叶散落，无声控诉着过往的掠夺。"
        $ hide_all_chars()
        "你并未急于回应，目光掠过那些未署名的机密手稿，那是操控局势的隐秘纽带。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“撤兵在即，粮草却成了最后的筹码。先报上征粮与存粮的详细记录，我要看清底牌再定对策。”"
        $ hide_all_chars()
        "你提起墨笔，在投诉单上划下冷硬批注。笔锋如刀，既安抚民心，又暗藏威慑。窗外远处营帐渐熄灯火，你合上卷宗，嘴角微扬。王冠虽不在头顶，但这方寸书房的静谧，正是你编织权谋之网的中心。"
    if route == 'holy_guardian':
        $ hide_all_chars()
        "三月的寒风穿过艾登堡议事厅的窗棂，你解下沾泥的披风，指尖拂过桌上厚厚一摞泛黄收据。和平委员会的印章尚带余温，停战协议已生效，但饥荒的阴影未散。"
        $ hide_all_chars()
        "书记官瑟缩着递来查核名单，低声问：“大人，这些征粮记录……由谁核对？”你未答，目光扫过窗外枯枝，心中盘算着救济粮的分配。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“先封存原件，只核对总量。救济名单按户重排，优先孤老。”"
        $ hide_all_chars()
        "你抓起羽毛笔，在空白册页上写下第一行指令。墨迹未干，窗外传来孩童觅食的哭闹声，提醒着你和平仅仅是开始。"
    if route == 'peoples_lord':
        $ hide_all_chars()
        "三月的寒风卷着泥土气息涌入艾登堡。你站在议事厅高台，俯瞰下方。两列散兵与衣衫褴褛的难民混杂站立，眼神中交织着警惕与疲惫。墙外焦土尚未清理。村代表颤巍巍上前，手中攥着枯黄的麦种样本。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“春耕不能误。先听听各户的具体需求，住处与粮食的调配方案，待听取汇报后再做决定。”"
        $ hide_all_chars()
        "书记官迅速记录，笔尖沙沙作响。你目光扫过众人紧绷的面容，指尖轻叩扶手。墙外风声渐紧，你深知这不仅是生存之战，更是重塑秩序的关键时刻。沉默在厅内蔓延，等待着你的下一步决断。"
    if route == 'vassal':
        $ hide_all_chars()
        "三月春寒未消，你指尖划过羊皮纸上的贡粮清单，墨迹尚湿。金鹰旗虽仍高悬，但王后旗已压在其上，象征着你一周前签下的附庸契约。旧守军编制减半，另一半守军已归田务农，留守的士兵眼神游移，士气低落。"
        $ hide_all_chars()
        "书记躬身低语：“大人，春播需良种，但协约规定每年纳贡两次，若兼顾春播与贡粮，恐有缺口。”你握紧笔杆，指节泛白。领地名义上归你管理，实则每一步行事皆受协约束缚，如履薄冰。"
        $ hide_all_chars()
        "窗外春泥湿润，远处战报不明，你深知此刻唯有稳住领务，方能在这权力的夹缝中求得一线生机。"
    if route == "truth":
        if truth_declined_regency:
            scene bg postwar_castle with dissolve
            $ hide_all_chars()
            "三月的寒风仍带着刺骨凉意，艾登堡的城墙在晨光中显得愈发肃穆。奥尔德里克躬身将厚实的账册呈上，低声道：“大人，春耕缺种，流民安置亦需定夺。”"
            $ hide_all_chars()
            "你接过那沉甸甸的卷宗，指尖划过粗糙的纸页，心中那份因复仇而燃起的怒火已逐渐冷却，取而代之的是沉甸甸的责任与决断。"
            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "“把旧账翻开，我要看每一粒麦种的去向。”"
            $ hide_all_chars()
            "你目光如炬，扫过那些触目惊心的数字。王都的官职已被你拒之门外，此刻你唯有扎根于此。你提笔朱批，决意以雷霆手段重整领内秩序，让这片土地在鲜血洗礼后，真正迎来复苏的春天。"
        else:
            scene bg study with dissolve
            $ hide_all_chars()
            "三月的风仍带着料峭寒意，你站在艾登堡领主府的书房窗前，指尖轻叩着那份刚收到的王都任命书。公爵的徽章沉甸甸地压在心头，真相大白后的荣耀并未冲淡你对领地的牵挂。"
            $ hide_all_chars()
            "短假将尽，你转身看向候在阴影中的书记官，目光扫过桌上堆积如山的卷宗，语气平静却不容置疑。"
            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "“本季最急之事是什么？”"
            $ hide_all_chars()
            "书记官躬身行礼，声音低缓：“粮种分配方案尚未定夺，春播在即。”你眉头微蹙，手指在地图上划过几条河流的走向。公函与代理人虽能处理后续琐事，但这关乎根基的第一笔账，必须由你亲手敲定。"
    if route == "iron_lord" and postwar_before["iron_battle_outcome"] == "pyrrhic":
        $ hide_all_chars()
        "议事厅内烛火摇曳，你指尖划过名册上冰冷的数字：阵亡[iron_battle_dead]人，受伤[iron_battle_wounded]人。每一笔墨迹都沉重如铅，压得你几乎无法呼吸。"
        $ hide_all_chars()
        "惨胜的欢呼早已远去，此刻只有死寂在蔓延。"
        $ hide_all_chars()
        "雷恩带着包扎好的手臂踉跄上前，脸色苍白却眼神坚定。他低声汇报：“大人，伤者与家属的登记需即刻启动，以免谣言四起，动摇军心。”你合上名册，深知这不仅是统计，更是安抚。"
        $ hide_all_chars()
        "胜利并非终点，而是另一场漫长疗愈的开始，你必须确保每一个名字都被铭记，每一份痛苦都被妥善照料。"
    call postwar_food_scene from _call_postwar_food
    call postwar_project_scene from _call_postwar_project
    call postwar_muster_scene from _call_postwar_muster
    call postwar_politics_scene from _call_postwar_politics
    call postwar_companion_scene from _call_postwar_companion
    call postwar_summer_scene from _call_postwar_summer
    $ postwar_complete()
    $ hide_all_chars()
    "初夏的余温透过石窗渗入大厅，你将整理好的卷宗合上，指尖残留着墨迹的微凉。议事桌旁烛火摇曳，映照着空荡的座椅。城堡外传来铁匠铺有节奏的锤击声，与远处马厩的马嘶交织，那是日常运转的脉搏。"
    $ hide_all_chars()
    if _pw_previous_music:
        $ play_music(_pw_previous_music, fadein=2.0)
    return

label postwar_food_scene:
    scene bg council_hall with dissolve
    $ postwar_phase = "food"
    $ hide_all_chars()
    "书记躬身将种粮需求卷宗展开，指尖轻压羊皮纸角，确保字迹清晰可见，随后依次铺开断粮家庭名单与存粮记录，最后放下商人来信，目光低垂静候你的决断。"
    if postwar_before["built_granary"]:
        $ hide_all_chars()
        "议事厅内烛火摇曳，书记官躬身呈上公仓账册，指尖轻点那几行墨字。他抬眼望向你，低声询问是否依此推行。"
        $ hide_all_chars()
        "“种粮需留足春播，不可挪动分毫。”他语气恳切，目光紧锁你的神情，似在等待裁决，“余下口粮可按户借贷，秋后原数归还，以此解燃眉之急。”"
        $ hide_all_chars()
        "你垂眸审视账目，指尖在木案上无意识地敲击，沉默片刻后未置可否。书记官静立一旁，屏息等候，厅内只余炭火噼啪作响。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“此策可行，但需细核各户实情，莫让贪墨者钻了空子。”"
        $ hide_all_chars()
        "你终于开口，声音沉稳，目光扫过账册，示意书记官将草案留在案上，准备当场定夺。"
    else:
        $ hide_all_chars()
        "书记官躬身递上几卷泛黄的账册，指尖微微颤抖。他低声解释：“大人，各村小仓的存粮记录多依据去岁秋收估算，未曾更新。若直接调拨，恐有误算。”"
        $ hide_all_chars()
        "“账目滞后便是隐患。”你皱眉翻阅，指尖划过那些模糊的数字，“立刻派人实地核查，务必确认现有余粮，不得虚报。”"
        $ hide_all_chars()
        "书记领命退下，厅内重归寂静。片刻后，他又折返，身后跟着几位面色凝重的粮官，手中捧着新的调粮方案，静候你的决断。"
        $ hide_all_chars()
        "“核查结果未出，暂不执行调拨。”你合上账册，目光扫过众人，“先听你们的提议，结合实况再做定夺。”"
    if "villages" in postwar_options("food"):
        $ hide_all_chars()
        "议事厅内，尘土与麦香交织。几位身着粗布麻衣的村民代表躬身而立，手中攥着泛黄的请愿书。他们来自数月前度过饥荒的村落，当前三月，以前储存的种粮仍有余量。"
        $ hide_all_chars()
        "眼神中既有感恩，也透着谨慎与试探，静静等待着你的决断。"
        $ hide_all_chars()
        "“大人，吾等感念昔日救命之恩。今村中留有余种，愿借予邻近缺种农户。”"
        $ hide_all_chars()
        "为首的老者双手捧起书卷，声音略显紧绷，目光紧锁着你的面容。他身后几人微微点头，显然早已商议妥当，只待你回应。"
        $ hide_all_chars()
        "“只求领地立契担保，秋后按原数归还，绝不短少一粒。”"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "\"此事关乎全领收成，容我细思。\""
        $ hide_all_chars()
        "你并未当场应允，指尖轻敲桌面，目光扫过众人期待的神情。厅内空气凝滞，只有远处风车转动的低鸣，考验着这场博弈的耐心。"
    else:
        $ hide_all_chars()
        "三月的风裹着湿冷钻进议事厅，书记合上账册，目光扫过几位面色凝重的村长。“各村眼下先保自家春耕，还没有给共同借粮担保。”"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“那就把这条路先搁置。”"
        $ hide_all_chars()
        "你指尖在桌案上轻轻敲击，声音平静却不容置疑：“我不需要此刻的恐慌性表决。去列出其他调拨办法，把库存余粮、商路置换方案全部摊开在桌上。”"
        $ hide_all_chars()
        "书记迟疑片刻，低声应道：“遵命，大人。”"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“记住，我要的是可行的方案，不是替我分担责任的空头支票。父亲的血还没干，艾登堡经不起任何一次错误的豪赌。”"
    if postwar_before["harsh_with_refugees"]:
        $ hide_all_chars()
        "三月寒风卷着枯叶，你立在议事厅门口。父亲遇害数月，旧日被你驱赶的难民如今排队领取口粮。他们目光警惕，认出门口卫兵后便死死攥紧衣角，只肯报出户数，绝口不提姓名。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“不必多言，只报户数即可。”"
        $ hide_all_chars()
        "书记低头在羊皮纸上一笔一划记录，指尖因寒冷微微发颤。“领主大人，这些需求紧迫，是否要在此听取旧日申诉？”他抬头试探，目光中藏着对旧怨重燃的担忧，不敢直视你的双眼。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“先登记眼下需求。至于旧事，容后再议。”"
        $ hide_all_chars()
        "人群发出一阵低沉的骚动，像是紧绷的弦稍松。书记合上簿册，退后半步，将空间让给那些瑟缩的身影。你站在原地未动，指尖无意识摩挲着剑柄，寒意顺着脊背攀爬。"
    if postwar_before["gov_merchant_outcome"] == "monopoly":
        $ hide_all_chars()
        "书记将那份报价单轻轻推至案头，墨迹未干的数字在烛光下显得格外刺眼。\"六十五金币，艾登堡领主。\"他语气平淡，却隐含试探，\"这是商会为这批应急粮开出的唯一条件。\""
        $ hide_all_chars()
        "他指尖划过桌上另外几张泛黄的调粮方案，纸张摩擦发出细微声响。\"此单成交与否，关乎您能否稳住民心。\"书记抬起眼，目光锐利如刀。"
        $ hide_all_chars()
        "你凝视着那张单子，心中默算着父亲遇害后的权力真空，\"若我拒绝，商会便会转售他人？\""
        $ hide_all_chars()
        "书记微微颔首，嘴角勾起一抹不易察觉的弧度。\"正是。粮价一日三变，犹豫便是损失。\""
    elif postwar_before["gov_merchant_outcome"] == "regulated":
        $ hide_all_chars()
        "书记推过那张厚重的羊皮纸，指尖轻点着墨迹未干的数字。“整批应急粮，三十五金币。”"
        $ hide_all_chars()
        "他垂首整理袖口，语气平淡无奇：“这是账房核过最严的价，领主大人。若您嫌贵，旁的办法……”"
        $ hide_all_chars()
        "你盯着那串数字，指节抵在桌沿，没有立刻签字。"
        $ hide_all_chars()
        "书记抬起眼，目光锐利地扫过你紧绷的下颌线，似在试探底线。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "父亲遇害后，每一枚金币都沾着血腥。这价格……"
        $ hide_all_chars()
        "书记静候回应，烛火摇曳，将他的影子拉得细长，如悬在头顶的利剑。"
    else:
        $ hide_all_chars()
        "书记将羊皮卷推至你面前，指尖因紧张而微微颤抖。“北路商人的报价是五十金币，”他低声说，“这是整批应急粮，仅此一份。”"

label postwar_food_menu:
    menu:
        "启用公仓留种，实行按户借粮制" if 'stores' in postwar_options('food'):
            if postwar_choose('food', 'stores'):
                scene bg postwar_granary with dissolve
                $ hide_all_chars()
                "潮湿的仓房内，霉味与陈谷气息交织。你指尖划过封存的木箱，目光扫过书记摊开的账册。种粮被严格隔离，口粮借据按户整齐排列。"
                $ hide_all_chars()
                "“大人，所有收据均已核对无误。”书记推了推眼镜，“首批领粮户已在门外等候，后续粮源仍需筹措。”"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "“告诉外面的人，按登记名单入场，不得喧哗。”"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "“你继续清点余量，务必确保春播种子分毫不动。”"
                $ hide_all_chars()
                "书记点头记录，笔尖沙沙作响，门外隐约传来饥民压抑的窃语。"
        "邀请曾受助村庄签订共济借据" if 'villages' in postwar_options('food'):
            if postwar_choose('food', 'villages'):
                $ hide_all_chars()
                "三月春寒料峭，大厅内烛火摇曳。书记捧着两份文书立于案前，神情肃穆。老村长颤抖着双手，在出借种粮数额上按下指印，声音微颤：“请留一份借据，我们需凭此立契。”"
                $ hide_all_chars()
                "几位缺种的农户紧随其后，在秋后还原数处签字画押，眼神中透着感激与决绝。书记高声宣读：“依约，艾登堡领地为此作保，若有违约，由领主府承担。”"
                $ hide_all_chars()
                "“粮车即刻出发。”你放下朱笔，目光扫过众人，语气冷硬却坚定，“记住，这是借，不是施舍。秋收时，我要看到每一粒粮食都回到出借村庄。”"
                $ hide_all_chars()
                "老村长深深一揖，农户们纷纷低头称是。沉重的粮袋被抬上马车，马蹄声碎，打破了清晨的寂静。"
        "从商队购粮（[pw_food_cost]金币）" if 'market' in postwar_options('food'):
            if postwar_choose('food', 'market'):
                $ play_sound("audio/sfx/coin_drop.ogg")
                $ hide_all_chars()
                "尘土在午后的光柱中飞舞。你盯着那辆吱呀作响的马车，车轮碾过鹅卵石，发出沉闷的声响。书记官捧着账册，神情紧绷地跟在你身后，手中的羽毛笔悬在半空，随时准备记录这最后的重量。"
                $ hide_all_chars()
                "“称重符合单据，分毫不差。”书记低声念道，将一张盖了红印的收据递到你面前，“这是第一批应急粮，大人。金币已如数结清，粮车正驶向贫民区。”"
        "缩减城堡用度，分批发放现有存粮" if 'ration' in postwar_options('food'):
            if postwar_choose('food', 'ration'):
                $ hide_all_chars()
                "你站在艾登堡议事厅中央，目光扫过堆积如山的账册，心中权衡着削减非必要用度的决断。节余的粮食虽不多，却是断粮家庭此刻唯一的希望。"
                $ hide_all_chars()
                "书记官躬身领命，语气坚定地向你保证，厨房与账房将即刻核实节余，严格依照名册发放，绝不出现冒领或遗漏。你微微颔首，深知这只是应急之策，种粮的缺口仍如阴云笼罩，后续安排刻不容缓。"
    if not postwar_food:
        jump postwar_food_menu
    return

label postwar_project_scene:
    scene bg council_hall with dissolve
    $ postwar_phase = "project"
    $ hide_all_chars()
    "议事厅内烛火摇曳，工头躬身呈上卷轴，指尖轻点泛黄羊皮纸。田渠淤塞、道路塌陷与房舍漏雨，三项修缮任务并列眼前。工匠人手仅够支撑其一，农户们屏息凝视，等待你的决断。"
    $ hide_all_chars()
    "沉重的空气压迫着呼吸，每一个选择都关乎领地存亡。你紧攥扶手，目光扫过众人期盼的脸庞，权衡利弊，静待开口。"

label postwar_project_menu:
    menu:
        "优先疏浚水渠，确保春耕用水" if 'fields' in postwar_options('project'):
            if postwar_choose('project', 'fields'):
                scene bg postwar_fields with dissolve
                $ hide_all_chars()
                "渠泥未干，你卷起裤脚站在田埂，指尖划过湿润的土块。书记捧着账册在旁记录，声音干涩：“大人，自愿短工已登记日工报酬，服役者仍按旧制轮值，无人闹事。”"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "“很好。钱要花在刀刃上，别让人心寒。”"
                $ hide_all_chars()
                "你望向远处，清澈的水流正顺着新修的水渠涌入干裂的农田。远处传来铁锹入土的闷响，农户们正弯腰补种麦苗，动作虽慢却井然有序。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "“其余墙垣只修补塌损之处，莫添新料。”"
                $ hide_all_chars()
                "书记低头落笔，笔尖沙沙作响：“遵命。春季农时紧迫，其余工程暂缓。”"
        "优先修复运粮道路，恢复商队通行" if 'road' in postwar_options('project'):
            if postwar_choose('project', 'road'):
                if postwar_route == "vassal":
                    scene bg postwar_fields with dissolve
                else:
                    scene bg postwar_castle with dissolve
                $ hide_all_chars()
                "雨后的泥泞裹挟着碎石，工头指着前方深陷的车辙喊道：“大人，这段路基已塌，若不先填实，商队必陷。”"
                $ hide_all_chars()
                "“先修这里。”你踩上湿滑的木料，指尖划过断裂的车轴，“艾登堡的粮道不能断在车轮之下。”"
                $ hide_all_chars()
                "书记在旁记录，笔尖沙沙作响：“已命各村自管田地，道路工程即刻动工。您确认优先处理陷车点，其余路段暂缓？”"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "“田间之事暂由村民自理。我要的是路通，不是景美。初夏前，第一批商车必须抵达。”"
                $ hide_all_chars()
                "书记合上账本，低声附和：“如此安排，待初夏商车归来，结果自见分晓。碎石与木料已备齐，工头领命去了。”"
        "优先扩建现有诊所，安置伤病者" if 'clinic' in postwar_options('project'):
            if postwar_choose('project', 'clinic'):
                $ hide_all_chars()
                "艾登堡议事厅内烛火摇曳，医师指着旧平面图，指尖停在空旷角落：“此处需增设六张床位，西侧开辟洗涤间。”工头展开羊皮卷，迅速排定工期：“工匠即刻进驻，其他石作工程暂缓。”"
                $ hide_all_chars()
                "你注视图纸，权衡利弊，决定优先保障医疗资源。窗外寒风呼啸，厅内气氛凝重，众人目光聚焦于你，等待最终指令。"
    if not postwar_project:
        jump postwar_project_menu
    return

label postwar_muster_scene:
    $ postwar_phase = "muster"
    scene bg council_hall with dissolve
    $ hide_all_chars()
    "议事厅外，几名服役农户瑟缩在寒风中，眼神焦虑地望向紧闭的大门。厅内炭火微温，书记捧着泛黄的名册走近，低声道：“大人，春耕在即，各家田垄亟待耕作。”"
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "“留用者需护送粮车，返乡者则缺人手防守。这名册上，哪些人家中确已无丁？”"
    $ hide_all_chars()
    "书记翻动纸页，指尖停在几行名字上：“这几户仅剩老弱，若强留恐误农时；若放归，运粮队便少了几分战力。两头皆难周全。”"
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "“分批返乡与暂留护送，利弊各半。我需要更确切的消息，才能定夺。”"
    if postwar_before["ch5_pay_advance_pension"]:
        $ hide_all_chars()
        "书记伏案细核开战前预付抚恤收据，逐笔比对服役名册，将已领金额严谨记于对应人名下，待付项另列清单。你示意他将两份记录合并保存，以备稍后拨款核对。"
    else:
        $ hide_all_chars()
        "三月艾登堡议事厅内，书记官正逐一登记服役证明与伤亡家属申请。你要求姓名和住处务必清晰，今日先保存待付名册，稍后再议拨款。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "今日先保存待付名册，稍后再议拨款。"
        $ hide_all_chars()
        "书记官点头，将写满名字的羊皮卷小心卷起，放入橡木箱中。"
    if postwar_before["built_watchtower"]:
        $ hide_all_chars()
        "“领主，斥候回报，商队已过灰石岭，正缓行于北坡隘口。”书记展开地图，指尖轻点那条蜿蜒红线，“他们将在三岔路转向，那里林密路窄，是接应的唯一时机。”"
        $ hide_all_chars()
        "你盯着地图上那条熟悉的路线，指尖无意识地叩击着桌面。"
        $ hide_all_chars()
        "“按旧例，派第二队去接应。”你声音冷硬，目光未离地图，“望楼的哨位不能撤，这座塔是我前几个月建起的预警线。”"
        $ hide_all_chars()
        "书记微微迟疑，压低声音：“但需确认商队抵达岔路的确切时刻，以便与原有的护送班次精准对接。”"
        $ hide_all_chars()
        "你猛地抬头，眼神如刀：“时刻必须分毫不差。让望楼即刻回报商队抵达岔路的具体时间，确保接应班次无缝衔接。若误了接应时辰，唯他们是问。”"
        $ hide_all_chars()
        "书记躬身应诺，迅速提笔记录：“遵命。即刻核对商队抵达时刻，调整接应班次。望楼依旧值守，直到商队安全入堡。”"
    else:
        $ hide_all_chars()
        "雨水顺着巡逻兵湿透的铠甲滴落在石板地上，汇成一小滩浑浊的水渍。他喘着粗气汇报，往返岔路需一个半时辰，且因望楼未建，消息传递全靠人力。"
        $ hide_all_chars()
        "书记官展开那张泛黄的轮值表，指尖在空白处停顿，目光锐利地扫向你，等待这季护送安排的决断。"
    if postwar_route == "vassal":
        $ hide_all_chars()
        "烛火在石室摇曳，映照着桌上那份刺眼的名单。书记垂首立于案前，指尖轻点着几行名字。空气中弥漫着陈旧的墨味与压抑的沉默。你盯着那些被划去的名字，那是父亲旧部最后的痕迹，如今已如落叶归田。"
        $ hide_all_chars()
        "“领主大人，这是获准留下的编制。”书记的声音干涩如枯叶摩擦，“本季护送与轮值，皆需从此半编名册中指派。协约白纸黑字，不容更动。”"
        $ hide_all_chars()
        "“半数兵力撤去，若边境有变，谁来填补这致命的空缺？”你强压怒意，手指攥紧椅扶手，指节泛白，“既然早已知晓减半，便不必再以此试探我的底线。”"
        $ hide_all_chars()
        "书记并未抬头，只是将名单缓缓推至你面前，语气平淡得近乎冷酷：“王后的律令即是边境的防线。请领主大人依照名单签署，切勿让旧情干扰了大局。”"

label postwar_muster_menu:
    menu:
        "批准分批返乡，保留必要轮值" if 'return' in postwar_options('muster'):
            if postwar_choose('muster', 'return'):
                $ hide_all_chars()
                "艾登堡议事厅内尘土微扬，你指尖划过羊皮纸，将最缺劳力的临时征召者分批划出。书记官提笔在原名册旁标注返乡日期，墨迹未干便高声诵读名单。你示意各队队长上前确认，目光扫过那些渴望归田的面孔。"
                $ hide_all_chars()
                "原本紧绷的神经此刻稍缓，守军依旧按剩余班次轮值，粮车护送任务未减。你低声吩咐：“按册执行，莫误农时。”"
        "暂留护送队，优先保障运粮安全" if 'escort' in postwar_options('muster'):
            if postwar_choose('muster', 'escort'):
                $ hide_all_chars()
                "艾登堡议事厅内烛火摇曳，你指尖轻点桌案，目光扫过众人，语气沉稳地宣布暂留必要护送人员，并确立按旬轮换的规矩。"
                $ hide_all_chars()
                "书记官伏在原名册上，笔尖沙沙作响，郑重记下第一趟护送的具体日期，以及首批待换班人员的姓名，墨迹未干。"
                $ hide_all_chars()
                "你审视着这份更新后的名册，确认无误后合上卷轴，抬眼望向窗外渐亮的天色，心中盘算着接下来的调度与权谋布局。"
    if not postwar_muster:
        jump postwar_muster_menu
    return

label postwar_politics_scene:
    $ postwar_phase = "politics"
    scene bg council_hall with dissolve
    $ play_sound("audio/sfx/letter_open.ogg")
    if postwar_route == "iron_lord":
        if postwar_before["self_rule_declared"]:
            $ hide_all_chars()
            "北境的风裹挟着三月残雪，刮过议事厅冰冷的石柱。你端坐于主位，目光扫过六城代表紧绷的面容。十二镇的粮车尚未集结，三处关隘的守备也亟待厘清。一位代表压低声音说道：“若按旧例摊派，我镇恐难支撑。”"
            $ hide_all_chars()
            "另一人则急切反驳：“盟主初立，岂可在此时显露疲态？”"
            $ hide_all_chars()
            "厅内陷入短暂的死寂，炭火噼啪作响。你并未立刻回应，而是指尖轻叩扶手，静待各方权衡利弊。众人的视线汇聚于你，空气中弥漫着焦虑与试探。你深知，这不仅是粮食的分配，更是权力的初次博弈。"
            $ hide_all_chars()
            "沉默是你此刻最有力的武器，你在等待他们自行打破僵局，或是向你寻求最终的裁决。"
        else:
            $ hide_all_chars()
            "艾登堡议事厅内烛火摇曳，书记官将两张泛黄的羊皮纸推至你面前。农户攥紧粗糙的衣角，军需官则傲慢地抱臂而立，双方争执的征用数量在墨迹中模糊不清。"
            $ hide_all_chars()
            "书记官躬身低语：“大人，是您亲自查验，还是交由地方管事？”"
            $ hide_all_chars()
            "你指尖轻触纸面，目光在两张收据间游移，沉默如铁幕般笼罩着大厅，等待着你做出最终裁决。"
        if postwar_before["iron_postwar_policy"] == 'clemency':
            $ hide_all_chars()
            "三月寒意未消，你接过那份征用清单，指尖轻触墨迹。此前释放战俘、缔结平等盟约的举措已显成效，对方主动送来核对文书，正是信任落地之时。"
            $ hide_all_chars()
            "你目光扫过条目，心中权衡利弊，深知此刻严谨核对不仅是履行契约，更是向盟友展示艾登堡的公正与效率，为长远局势铺路。"
            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "“按盟约，双方各派一人现场清点。请转告贵领，我的核查官明日抵达。”"
            $ hide_all_chars()
            "你合上卷轴，语气平稳却不容置疑。这份从容源于底气，你确信盟约稳固，便无需在细节上示弱，只需依约行事，让规则成为最有力的盾牌。"
        if postwar_before["iron_postwar_policy"] == 'execution':
            $ hide_all_chars()
            "三月寒意未消，议事厅内烛火摇曳。你端坐主位，目光扫过面前堆积的旧征用单。一名老农颤巍巍上前，指着清单上的马车与犁具，声音哽咽：“领主大人，那是我家唯一的生计，求您归还。”"
            $ hide_all_chars()
            "你并未立刻应允，而是抬手示意书记官停下记录，冷峻的面容下藏着深思。你深知判决已定，但民生亦需安抚。"
            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "“处决令与征用令是两码事。先把判决书归档，再单独核对这份财物清单。我要知道，哪些东西确属无辜者，哪些曾资敌。”"
        if postwar_before["iron_postwar_policy"] == 'annexation':
            $ hide_all_chars()
            "三月的寒风卷着残雪拍打窗棂，你盯着案上两份对不上的税册，指尖在空栏处敲击。书记官瑟缩着低声请示：“大人，旧册与现户不符，这核对栏……”门外，旧管事的身影在阴影中僵立，似在等待命运的宣判。"
        if postwar_before["prince_pact_honored"]:
            $ hide_all_chars()
            "三月的风裹挟着湿冷的寒意，穿过艾登堡的石廊。你批阅完最后一份领务文书，指尖微凉。信使带来的平安讯息静静躺在案头，确认弗雷德里克王子的护送队正按约行进，未生变故。"
            $ hide_all_chars()
            "窗外，初春的嫩芽在灰暗中悄然萌发，仿佛预示着某种不可逆的变局。你望向王都的方向，心中盘算着那位尚未登基的王子归位后的权力版图，每一步都如履薄冰，却必须坚定前行。"
        elif postwar_before["prince_ally"] and not postwar_before["prince_betrayed"] and not postwar_before["self_rule_declared"]:
            $ hide_all_chars()
            "三月的寒风卷着残雪扑打窗棂，你拆开那封火漆半融的短函。字迹匆忙而冷硬，王子质问拥立之期，字里行间透着不耐与试探。你指尖摩挲着信纸边缘，深知盟约虽在，但空头支票无法长久安抚野心。"
            $ hide_all_chars()
            "你未提笔回信，而是将函件压在烛台之下，目光投向窗外灰蒙的庭院。"
            $ hide_all_chars()
            "你转身走向案头，在待复簿上记下“需确认护送路线”与“暂缓答复日期”。墨迹未干，你已决定以沉默换取时间。你明白，此刻的拖延并非背弃，而是为了在乱局中确立更稳固的立足点。"
    if postwar_route == 'shadow_king':
        $ hide_all_chars()
        "车夫攥紧那张泛黄的收据，指节因用力而发白。他压低声音，眼神游移地瞥向门口：“军爷借了货车，说是征用，可这签字潦草得可疑。我若出庭作证，怕是惹火上身。”"
        $ hide_all_chars()
        "他颤抖着从怀中掏出一份私查材料，纸张边缘磨损，“您瞧，这日期对不上。我还没敢细查，怕打草惊蛇。您看着办，我……我先退下。”"
    if postwar_route == 'holy_guardian':
        $ hide_all_chars()
        "烛光在石墙上投下摇曳的影子，和平委员会的印章静静躺在桌角，教会监督的旗帜高悬。神父的手指重重按在救济名册上，纸张边缘已磨损。"
        $ hide_all_chars()
        "“按现册发放，秩序不可乱。”"
        $ hide_all_chars()
        "村代表向前一步，粗糙的手掌摊开，指向门外瑟缩的新难民。"
        $ hide_all_chars()
        "“漏登者亦是主之羔羊，需共同核实。”"
        $ hide_all_chars()
        "粮食袋堆在角落，分量有限。神父目光冷峻，村代表眼神恳切。你站在两人之间，呼吸在寒冷空气中凝成白雾。选择权交到了你手中，空气凝固，等待你的决断。"
    if postwar_route == 'peoples_lord':
        $ hide_all_chars()
        "尘埃落定，城墙虽完好，城外却满目疮痍。归乡者指着被占的屋舍，眼中怒火未熄；难民蜷缩在门槛，瑟瑟发抖。"
        $ hide_all_chars()
        "“这是我的家！”原主人嘶吼，手指颤抖地指向那扇破门。"
        $ hide_all_chars()
        "“我们无处可去……”难民低语，声音破碎。"
    if postwar_route == 'truth':
        $ hide_all_chars()
        "审判庭的喧嚣渐息，先王遗诏案已结。文书官呈上成堆的羊皮卷，那是战时征用农具与牲口的赔偿请求。部分收据字迹清晰，墨迹未干；另一部分则双方各执一词，老农指着破犁哭诉，军官却坚称已付银币。"
    if postwar_route == 'vassal':
        $ hide_all_chars()
        "艾登堡议事厅内，烛火摇曳。你凝视着桌上两份册子，贡粮清单冰冷严苛，种粮记录却关乎春播生死。征收官焦躁地敲击桌面，催促道：“按约执行。”书记官低声提醒：“若不留种，明年必饥。”"
        $ hide_all_chars()
        "你指尖在两份数据间徘徊，权衡着战时保全与民生底线，沉默中酝酿着破局之策。"
    if postwar_route == "shadow_king" and postwar_before["dark_lily_joined"]:
        $ hide_all_chars()
        "烛光摇曳，暗百合的信使无声地将羊皮卷推至桌角，随即退入阴影。你展开证词，车夫颤抖的笔迹指向那辆失踪的货车。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“我需要找到签收人，让证据链闭合。”"
    if postwar_route == "truth" and postwar_before["queen_reconciled"]:
        $ hide_all_chars()
        "艾登堡议事厅内烛火摇曳，书记官指尖轻触那枚褪色的王后旧印，目光游移不定。他低声询问这份凭据该如何归档，声音里透着对旧主退隐的微妙迟疑。"
        $ hide_all_chars()
        "你并未抬头，只是将手中新征用的粮单推至桌角，示意他按既定流程处理。"
        $ hide_all_chars()
        "你平静地回应，让他将此印与其余待核凭据一并比对，无需特殊标记。书记官微微颔首，退下核对。厅内重归寂静，唯有羽毛笔划过羊皮纸的沙沙声，见证着权力更迭后秩序的重建。"

label postwar_politics_menu:
    menu:
        "推动各城推举代表，商议轮值机制" if 'delegates' in postwar_options('politics'):
            if postwar_choose('politics', 'delegates'):
                $ hide_all_chars()
                "三月寒风未歇，你端坐主位，目光扫过圆桌旁各城代表。众人正低声核对人手排期，气氛紧绷却有序。你并未急于索要粮草，而是将议题聚焦于轮值日期。一位代表起身拱手：“艾登堡愿守北口初旬。”"
                $ hide_all_chars()
                "你微微颔首，指尖轻叩桌面，确认其诚意。旁侧有人试探粮额，你抬手止住：“粮额暂缓，先定人手。”"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "“自治权保留，但职责不可推卸。艾登堡那份，我自会承担。”"
                $ hide_all_chars()
                "你语气平淡却不容置疑。代表们面面相觑，最终低头记录。制度在摩擦中艰难前行，你静观其变，深知磨合需时。"
        "先核实各城负担，再议分摊比例" if 'register' in postwar_options('politics'):
            if postwar_choose('politics', 'register'):
                $ hide_all_chars()
                "三月的寒风仍卷着雪沫拍打窗棂，你端坐于长桌主位，指尖轻叩桌面，目光扫过在场保留自治的各城代表。北境初春，冻土未解，粮草调度容不得半分虚浮。"
                $ hide_all_chars()
                "你沉声定下章程，要求各城先核耕户与仓账，待数据清晰再议分摊之策。"
                $ hide_all_chars()
                "众人面面相觑，随即点头应是。一位年长代表拱手道：“既如此，我等明日便呈上可核对的实录，眼下仍按旧制值守，联合调度待清点后再行商议。”"
                $ hide_all_chars()
                "你微微颔首，未再多言，只将那份空白的账册推至桌心，静待真相浮现。"
        "联络旧盟友，试行共管粮站" if 'depots' in postwar_options('politics'):
            if postwar_choose('politics', 'depots'):
                $ hide_all_chars()
                "长桌之上，羊皮纸铺陈如雪。北境寒风透窗而入，烛火摇曳，映照出诸位领主紧绷的面容。你指尖轻抵印玺，目光扫过每一双审视的眼睛，沉声宣告规则：公仓为枢，各领自记，互派核账，季度为期。"
                $ hide_all_chars()
                "墨迹未干，各方使者已低声商议运输路线。有人皱眉质疑损耗，有人急切确认存期。你静立不动，任由喧嚣在耳畔回荡，深知这纸契约不仅是粮草的流转，更是权力天平的微调。"
                $ hide_all_chars()
                "随着最后一枚印章落下，紧绷的空气骤然松弛。第一批马车已在庭院待发，车轮碾过冻土的声音，预示着北境联盟在脆弱平衡中迈出了试探性的一步。"
        "亲自核对征用与归还名册" if 'audit' in postwar_options('politics'):
            if postwar_choose('politics', 'audit'):
                $ hide_all_chars()
                "三月的寒风卷过艾登堡大厅，你强压倦意，亲自核对征用与归还名册。前原物主与现占用者并肩立于桌前，手指同时戳在收据不同字迹上，互相指责对方篡改记录。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "“请各自陈述依据，莫要争执。”"
                $ hide_all_chars()
                "你示意二人分开说明。原物主坚称原件遗失，占用者则出示新印契。你审视片刻，判定该条目存疑，遂取火漆将争议页封存，归入待查档案。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "“此部分暂且搁置，其余继续查验。”"
                $ hide_all_chars()
                "进度缓慢，积压纠纷仍多，你未敢松懈，继续翻阅下一卷。"
        "交原管事处理，留下申诉期限" if 'delegate' in postwar_options('politics'):
            if postwar_choose('politics', 'delegate'):
                $ hide_all_chars()
                "烛火在议事厅摇曳，将你的影子拉长在石墙上。管事躬身接过账册，指尖微颤，似有迟疑。你目光如炬，沉声吩咐本旬务必呈报结果，新申诉仍照常受理。他低头应诺，脚步匆匆离去，靴底敲击地面的声响渐远。"
                $ hide_all_chars()
                "厅内重归寂静，唯有窗外风声呜咽，吹动案上卷宗边角。你指尖轻叩桌面，等待那份迟到的公正。"
        "保护证人，用收据公开追偿" if 'witness' in postwar_options('politics'):
            if postwar_choose('politics', 'witness'):
                $ hide_all_chars()
                "你整理衣襟，将车夫引至侧厅阴影处，低声叮嘱他务必如实陈述运输细节，切勿提及任何额外指令。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "记住，只说你在关卡看到的和手里拿到的，其余一概不知。"
                $ hide_all_chars()
                "书记官接过泛黄的军方收据与车夫紧握的存根，指尖轻颤着比对墨迹日期，眉头紧锁却未发一言。"
                $ hide_all_chars()
                "你转身面向门口候命的军官，眼神冷冽如铁，示意他即刻返回军营传达问询，语气不容置疑。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "去告诉将军，账目疑点重重，若无异议，明日公堂见。"
                $ hide_all_chars()
                "军官躬身退下，脚步声在石廊回荡，你指尖轻叩桌面，静待那尚未落下的裁决之锤。"
        "暗中核查，先把粮车送回" if 'secret' in postwar_options('politics'):
            if postwar_choose('politics', 'secret'):
                $ hide_all_chars()
                "烛火在石室角落摇曳，你压低声音，指尖轻叩那张泛黄的收据边缘。目光扫过车号记录，确认无误后，你并未声张，而是将折好的纸条递向身旁的传令官。"
                $ hide_all_chars()
                "“去，私下找那位军官。”你语气平淡却不容置疑，仿佛在谈论天气，“核对车号与收据，催促归还货车。切记，莫要惊动旁人。”"
                $ hide_all_chars()
                "传令官领命退下，厚重的木门合拢，隔绝了走廊里隐约的脚步声。你靠回椅背，指尖轻轻敲击扶手，等待那辆货车在无声中归位。"
        "先由教区登记，再发放救济" if 'parish' in postwar_options('politics'):
            if postwar_choose('politics', 'parish'):
                $ hide_all_chars()
                "烛光在石墙上投下摇曳阴影，你指尖轻点那本厚重的羊皮名册，确认了最后几户已核实家庭的名单。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "按此册发放救济，先顾眼前人。"
                $ hide_all_chars()
                "你向身旁的神职人员示意，声音沉稳却不容置疑。新来者仍需在门外等待，直到核实完毕。"
                $ hide_all_chars()
                "监督的修士在一旁记录，眼神锐利并未离去。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "本季工作照常，教会监督继续。"
                $ hide_all_chars()
                "你合上名册，目光扫过窗外排队的长龙，深知权谋在于秩序而非仁慈。"
        "教区与村代表共同核对" if 'joint' in postwar_options('politics'):
            if postwar_choose('politics', 'joint'):
                $ hide_all_chars()
                "你示意书记官将羊皮卷摊开，村代表的手指粗糙却稳健，逐行核对那些陌生面孔。尘土在午后的光柱中飞舞，记录墨迹未干。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "登记必须详尽，本季仅试行此法，教会监督依旧。"
                $ hide_all_chars()
                "书记官低声复诵：“不承诺即刻发粮，但名单确凿。”难民们屏息等待，眼神中交织着焦虑与期盼。"
                $ hide_all_chars()
                "你合上卷宗，指尖轻叩桌面，目光扫过众人。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "秩序先于救济，这是底线。"
                $ hide_all_chars()
                "村代表点头，转身安抚人群，低语声渐起，如风过麦田。"
        "当面听取各户申诉" if 'hear' in postwar_options('politics'):
            if postwar_choose('politics', 'hear'):
                $ hide_all_chars()
                "烛火在石墙上投下摇曳的阴影，你翻开厚重的羊皮卷，笔尖悬停在空白处。面前坐着衣着褴褛的难民与面色铁青的原主，双方目光如刀般交错。你抬手示意安静，声音沉稳而冷冽，不容置疑。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "“暂住不等于拥有。在房契核实之前，你们只是借居者。”"
                $ hide_all_chars()
                "原主猛地拍桌，胡须颤抖，指着窗外那栋被强占的石屋，眼中怒火中烧。"
                $ hide_all_chars()
                "“那是祖传的宅邸！他们趁乱闯入，如今还要我等待？”"
                $ hide_all_chars()
                "你未动声色，只是将记录笔重重落下，墨迹晕染开来，如同这僵持的局面。"
        "先按街坊安排临时住处" if 'wards' in postwar_options('politics'):
            if postwar_choose('politics', 'wards'):
                $ hide_all_chars()
                "你站在泥泞的街角，手指划过粗糙的羊皮卷，逐行核对那些惊恐未定的面孔。寒风卷着尘土拍打你的长袍，你并未退缩，而是冷静地指向几处尚有空房的石屋。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "“听好了，这里只是临时避难所。屋顶能遮雨，门能挡贼，但墙内的砖石归属仍悬而未决。”"
                $ hide_all_chars()
                "你刻意加重了最后几个字的语气，目光扫过人群，确保无人误解。一名老妇颤巍巍地追问，你立刻打断，强调产权核查尚未完成，任何宣称拥有房产的行为都需等待法庭裁定。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "“先活下来，再谈所有权。别把暂时的栖身之地当成永久的家产。”"
                $ hide_all_chars()
                "你转身走向下一户登记点，身后传来嘈杂的议论声，但你清楚，秩序已在这混乱中艰难地建立起来。"
        "逐案听证，允许双方举证" if 'appeals' in postwar_options('politics'):
            if postwar_choose('politics', 'appeals'):
                $ hide_all_chars()
                "烛火摇曳，艾登堡议事厅内尘埃在光束中飞舞。你端坐高椅，目光扫过面前堆积如山的案卷。农户颤抖着递上泛黄存根，军需官则傲慢地展开厚重册簿。书记官清瘦的手指划过纸面，逐项诵读日期与粮数。"
                $ hide_all_chars()
                "数字的微小偏差在寂静中显得刺耳。你抬手示意暂停，要求双方陈述矛盾之处。随后，你唤来原经手文书员，让他仔细辨认笔迹。"
        "先归还没有争议的财物" if 'restitution' in postwar_options('politics'):
            if postwar_choose('politics', 'restitution'):
                $ hide_all_chars()
                "铁匠铺内尘土飞扬，你亲手将那些完好无损的犁铧与镰刀搬回货架。老铁匠浑浊的眼中闪过一丝惊讶，随即低头擦拭着工具，低声嘟囔着“总算有点样子了”。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "这些农具既无争议又确实在库，先归还原主，免得误了春耕。"
                $ hide_all_chars()
                "你转身指向角落那堆被绳索捆扎的器物，语气平静却不容置疑。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "至于其余物件，暂且封存待查，任何人不得擅动。"
                $ hide_all_chars()
                "围观的农人交头接耳，有人嘀咕着是否还要扣钱，但见你神色淡然，并未提及任何罚金，便纷纷散去。"
        "按协约申请暂缓征收种粮" if 'petition' in postwar_options('politics'):
            if postwar_choose('politics', 'petition'):
                $ hide_all_chars()
                "三月艾登堡议事厅内，寒风透过石窗缝隙侵入。你躬身向征收官递交申请，请求将春播所需贡粮延后交付。书记官迅速附上种粮明细，墨迹未干。征收官审视片刻，收下文书，冷声道：“此件将送往王都等待答复。”"
                $ hide_all_chars()
                "你退后一步，看着那卷羊皮纸被放入公文箱，心中默默计算着王都信使往返的时日，祈祷王后的恩准能赶在春耕前抵达。"
        "列出分期贡单，先交可用部分" if 'installments' in postwar_options('politics'):
            if postwar_choose('politics', 'installments'):
                $ hide_all_chars()
                "征收官眉头紧锁，指尖轻敲账册，目光扫过窗外渐暗的天色。他压低嗓音，语气中带着不容置疑的严肃：“分批运送并非拖延，更非减额。每一车粮草都需有验讫文书，总数分毫不差。”"
                $ hide_all_chars()
                "他展开一张羊皮纸，上面密密麻麻记录着各批次的时间与数量，墨迹尚未干透。他指向其中一行，强调道：“此乃死限，逾期未至，依律论罪。”"
    if not postwar_politics:
        jump postwar_politics_menu
    return

label postwar_companion_scene:
    $ postwar_phase = "companion"
    scene bg study with dissolve
    if postwar_before["elena_romance"]:
        $ hide_all_chars()
        "烛火在艾登堡书房摇曳，将艾琳娜的影子拉长投射在堆满羊皮纸的案几上。她指尖轻抚过那些泛黄的申诉记录，眉头微蹙，眼神中透着关切与坚定。"
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "这些积压的冤屈若再不理，民心必乱。让我先梳理人名与证据链，你只需做最终裁定，可好？"
        $ hide_all_chars()
        "她抬起头，目光灼灼地注视着你，等待你的决断。空气中弥漫着陈旧墨水与蜡油的气味，时间仿佛在此刻凝固，只余下两人呼吸的细微声响。"
    elif postwar_before["marriage_route"] and (postwar_route != "vassal" or postwar_before["marriage_warm"]):
        $ hide_all_chars()
        "烛火摇曳，英格丽将一摞羊皮卷轻推至你面前，指尖划过那些尘封的收据与申诉书，神色平静却带着试探。"
        $ hide_all_chars("ingrid_img")
        show ingrid_img at left with dissolve
        ingrid "这些积压的账目若无人整理，只会成为你决策的迷雾。我可以代为分类，但最终的裁决权，依然在你手中。"
        $ hide_all_chars()
        "她微微垂眸，等待你的回应，艾登堡的寒风透过窗棂渗入书房，空气中弥漫着陈旧墨迹与未解的权谋张力。"
        $ hide_all_chars()
        "你审视着她，权衡着这份提议背后的忠诚与算计。"
    elif postwar_route != "vassal" or postwar_before["rel_aldric"] >= 50:
        $ hide_all_chars()
        "管家奥尔德里克仍留任，他抬起头，目光沉稳地注视着你，等待你的决断。"
        $ hide_all_chars("aldric_img")
        show aldric_img at left with dissolve
        aldric "“请允许我先核对人名与附件，剔除明显谬误，争议最终由您裁定。”"
        $ hide_all_chars()
        "书房内静得只剩羽毛笔搁置的轻响。奥尔德里克双手交叠于身前，姿态恭谨却透着试探。他观察着你的神色，等待是否授权他先行处理这些繁琐事务。"
    else:
        $ hide_all_chars()
        "书房烛火摇曳，书记躬身呈上那堆杂乱无章的申诉卷宗，指尖因紧张而微微发白。他低声提议由他先行整理人名与附件，以便你快速审阅。空气凝固，你凝视着他那双渴望信任的眼睛，权衡着效率与潜在的篡改风险。"
        $ hide_all_chars()
        "沉默在两人之间蔓延，你需在此刻做出抉择，是给予他这份权力，还是保持警惕亲自核查每一页记录，以防暗流涌动。"

label postwar_companion_menu:
    menu:
        "准你整理卷宗，但最终裁决权，唯我独掌。" if 'share' in postwar_options('companion'):
            if postwar_choose('companion', 'share'):
                $ hide_all_chars()
                "书房烛火微晃，对方接过你递来的名单与附件，指尖轻触纸页边缘。"
                $ hide_all_chars()
                "对方展开空白目录，笔尖悬停片刻，随即沙沙作响地记录起人名与事由。"
                $ hide_all_chars()
                "争议案件被单独搁置在你桌角，对方并未触碰，只留待你最终裁定。"
                $ hide_all_chars()
                "对方抬头瞥你一眼，目光沉静，继续低头核对细节，书房内只剩笔划声。"
        "亲自审阅所有请愿" if 'reserve' in postwar_options('companion'):
            if postwar_choose('companion', 'reserve'):
                $ hide_all_chars()
                "烛光在羊皮纸边缘投下摇曳阴影，协作者伸手欲接，你指尖轻按纸堆，未松分毫。"
                $ hide_all_chars()
                "你沉声道：“文书繁杂，需亲阅。”"
                $ hide_all_chars()
                "对方缩回手，低语：“愿为您递送。”"
                $ hide_all_chars()
                "你颔首：“只递送，勿核查内容。”"
                $ hide_all_chars()
                "对方退至案侧，静默整理纸张，动作克制而无异议。"
    if not postwar_companion:
        jump postwar_companion_menu
    return

label postwar_summer_scene:
    $ postwar_phase = "summer"
    if postwar_route == "truth" and not postwar_before["truth_declined_regency"]:
        $ hide_all_chars()
        "艾登堡的春雪初融，你清点完领务便匆匆折返王都履职。代理人每日呈递的记录如雪花般堆积，字里行间透着勤勉与谨慎。初夏微风拂过窗棂，你终于获准短假返乡。马车辘辘驶过乡间小路，泥土芬芳扑面而来。"
        $ hide_all_chars()
        "你怀揣着对落实情况的疑虑，目光扫过沿途田野，心中盘算着此次归乡将如何检验那纸面之上的治理成效。"
    scene bg council_hall with dissolve
    $ play_music("audio/music/hope.ogg", fadein=2.0)
    $ hide_all_chars()
    "初夏的暖风卷起桌案上的羊皮纸，新一批执行记录堆叠如山。你指尖划过那些墨迹未干的条目，目光扫过前几个月的安排，心中并未预设任何成败定论，毕竟秋收尚远。"
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "先别急着下结论，把这几份文书按时间顺序重新整理，我要看清脉络。"
    $ hide_all_chars()
    "你拿起羽毛笔，在空白处记下新的核查要点，窗外的蝉鸣渐起，提醒着季节的更替，而权谋的棋局仍在无声推进。"
    if postwar_seed_ready():
        scene bg postwar_fields with dissolve
        $ hide_all_chars()
        "初夏的微风拂过田垄，你缓步踏入村庄，目光扫过那片整齐的新绿。嫩绿的麦苗在晨光中舒展叶片，生机盎然。农户们正伏在案前，认真登记着苗情册上的数据。眼前的幼苗长势喜人，证实了春播工作已顺利收尾。"
        $ hide_all_chars()
        "虽然秋季的收成尚需时日等待，但此刻的繁荣景象让你心中稍安，确认了这片土地正遵循着季节的韵律稳步前行。"
    else:
        scene bg postwar_fields with dissolve
        $ hide_all_chars()
        "初夏的微风拂过稀疏的麦苗，你驻足凝视这片晚播的田地，目光扫过比邻田明显稀薄的绿意。随行的农户躬身低语，解释因播种延误，城里口粮尚待周全安排。你眉头微蹙，心中盘算着粮仓的余量与民生的安稳。"
        $ hide_all_chars()
        "指尖轻点地图，标记下这块田的位置，眼神坚定而冷静。你示意身后的书记官上前，准备让他继续核实供粮记录，确保每一粒粮食都能精准抵达需要的地方，以应对即将到来的挑战。"
    if postwar_project == "road":
        if postwar_route == "vassal":
            scene bg postwar_fields with dissolve
        else:
            scene bg postwar_castle with dissolve
        $ hide_all_chars()
        "初夏微风拂过新修路面，车夫卸货时感叹通行之速。你望向路边淤塞沟渠，将维护清单递给工头。他点头应下，转身召集人手。远处城堡阴影渐长，你整理袖口，目光扫过忙碌人群，心中盘算着下一段工程的预算。"
    else:
        if postwar_route == "vassal":
            scene bg postwar_fields with dissolve
        else:
            scene bg postwar_castle with dissolve
        $ hide_all_chars()
        "初夏的尘土在车轮下扬起，那辆满载的货车终于碾过碎石，缓缓停在城堡斑驳的石墙前。车夫勒紧缰绳，汗水浸透了他的粗麻衣，他跳下车辕，粗糙的手掌按在木箱上，确认封条完好无损。"
        $ hide_all_chars()
        "尽管因绕行未修路段而迟到了片刻，但货物一件不少。"
        $ hide_all_chars()
        "书记官快步上前，羽毛笔在羊皮纸上沙沙作响，冷静地记录着抵达时刻与绕行缘由。车夫喘着粗气，指着远处尘土未定的道路，低声嘟囔着路况的艰难，眼神中透着如释重负的疲惫。"
    if postwar_project == "clinic":
        scene bg council_hall with dissolve
        $ hide_all_chars()
        "晨光透过扩整后的诊所高窗，洒在分开的床位上。通道拓宽，医者穿梭其间，从容照顾着日常病患。你缓步走过，目光扫过那些尚未痊愈的伤员。"
        $ hide_all_chars()
        "一位老医者停下脚步，向你微微颔首，低声道：“大人，复查结果平稳，虽无新疫，但旧伤仍需静养。”"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“看来这里终于有了秩序。”"
        $ hide_all_chars()
        "你指尖轻触粗糙的木柱，感受着春日微风带来的些许暖意。没有新的危机，只有缓慢而坚定的恢复。"
    if postwar_safe_delivery():
        scene bg postwar_fields with dissolve
        $ hide_all_chars()
        "初夏的蝉鸣在岔路口聒噪，运粮车队缓缓停下，与早已等候的护送兵卒汇合。车夫跳下马车，从怀中掏出皱巴巴的交接单，双手递向值守士兵。士兵接过单据，目光如鹰隼般扫过墨迹，确认无误后用力点头。"
        $ hide_all_chars()
        "“货物清点无误，准许通行。”士兵的声音简短有力，随即挥手示意车队前行。车轮碾过碎石，发出沉闷的声响。你站在路边，看着货车平安抵达城门，紧绷的神经终于松弛下来，初夏的风吹散了旅途的燥热。"
    else:
        scene bg postwar_fields with dissolve
        $ hide_all_chars()
        "初夏的暑气蒸腾，商队终于抵达城门。你核对回报，人员货物皆在。书记官低头记录，笔尖沙沙作响，将多等的两天如实写入调度记录，供下次排班参考。"
        $ hide_all_chars()
        "他抬头瞥见你疲惫神色，轻声道：“大人，此乃稳妥之举，虽迟两日，却保了周全。”"
        $ hide_all_chars()
        "你未言语，只挥手示意放行，目光扫过那本厚重的册子，深知权谋之庭中，每一次延误都需被精准丈量，以免成为政敌攻击的把柄。"
    scene bg council_hall with dissolve
    if postwar_politics == 'delegates':
        $ hide_all_chars()
        "初夏的风穿过石廊，带来泥土与麦穗的气息。代表们刚结束护送交接，神色各异。你站在高台，目光扫过众人。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "诸位辛苦了。"
        $ hide_all_chars()
        "另一位年轻城主皱眉，语气急切：“北境苦寒，若分摊不均，恐生怨怼。”"
        $ hide_all_chars()
        "你微微颔首，示意众人落座。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "自治之基，在于互信。今日不谈强制，只论公平。"
        $ hide_all_chars()
        "众人沉默片刻，气氛稍缓。你翻开账册，指尖轻点几处数字。"
    if postwar_politics == 'register':
        $ hide_all_chars()
        "初夏的暖风穿过议事厅高窗，吹动桌上摊开的北境各城账册。你指尖轻抚过墨迹未干的数字，指尖微凉。这些账目由各城自愿提交，字迹各异，却真实记录了粮草流转。"
        $ hide_all_chars()
        "你并未急于合并仓储，而是选择保留原有值守。这种谨慎让盟内气氛稍缓，尽管联合调运尚未如共同仓储般顺畅运转。"
        $ hide_all_chars()
        "副手低声提醒：“盟主，若此时强行统一调度，恐生变数。”"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“账目清晰便是信任的基石。我不做旁观者，也不做独断者。”"
        $ hide_all_chars()
        "你合上账册，目光扫过在场众人。作为盟主，你深知平衡之道在于尊重而非压制。"
    if postwar_politics == 'depots':
        $ hide_all_chars()
        "初夏晨风拂过石阶，你步入公仓，指尖轻触新封的粮袋。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“试点仅涉此仓，诸君莫要误读。”"
        $ hide_all_chars()
        "你提高声调，确保厅内无人遗漏。"
        $ hide_all_chars()
        "“北境诚意可见，但各城账目仍独立，”领主在旁补充，语气缓和却坚定。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“待秋收后，再议扩区事宜。”"
        $ hide_all_chars()
        "众人颔首，笔尖在羊皮纸上沙沙作响，记录着这脆弱的共识。"
    if postwar_politics == 'audit':
        $ hide_all_chars()
        "初夏的燥热裹挟着尘土味，你指尖划过羊皮纸边缘，目光锁定那张泛黄的农家收据。墨迹虽淡，但数目与军需官的记录严丝合缝。你提起笔，在登记册上工整写下应返还的犁具清单，动作沉稳而克制。"
        $ hide_all_chars()
        "侍从低声禀报：“大人，另几份证词仍有出入，村民坚称损失更重。”你未抬头，只是轻轻合上卷宗，指尖在桌案上叩了两下。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "暂且记下疑点，待我亲自复核后再定夺。"
        $ hide_all_chars()
        "你起身走向窗边，窗外蝉鸣聒噪，远处的旗帜在风中猎猎作响。纠纷未了，你深知此刻的谨慎比仁慈更需勇气。"
    if postwar_politics == 'delegate':
        $ hide_all_chars()
        "初夏的蝉鸣透过半掩的窗棂渗入书房，案上堆积的常规登记卷宗已处理大半。地方管事恭敬地呈上最后一批无争议文书，你只需落笔盖章，效率显著提升。"
        $ hide_all_chars()
        "然而，一名衣衫褴褛的农户并未退去，他颤抖着手将一张皱巴巴的收据推至案前，眼中满是焦虑与不甘。管事在一旁低声道：“此人坚持对田亩丈量结果有异议。”"
        $ hide_all_chars()
        "你放下朱笔，目光越过堆积如山的公文，直视那双浑浊却坚定的眼睛。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "把收据放下。我不听空口辩解，只信白纸黑字。"
        $ hide_all_chars()
        "农户咬紧牙关，从怀中掏出一枚生锈的铁钉，那是界碑的标记物。"
        $ hide_all_chars()
        "管事欲上前阻拦，你抬手制止。你拿起那枚铁钉，指尖摩挲着锈迹，心中权衡着地方势力的微妙平衡与律法的公正底线。"
    if postwar_politics == 'witness':
        $ hide_all_chars()
        "初夏日光斜照议事厅，书记指尖划过羊皮纸，核对车夫收据与军方车号。墨迹未干，确认被征用货车归属无误。车夫领回自己的车，拿到正式归还文书，粗糙手掌紧攥纸张，如获至宝。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“文书已签，车号相符，即刻放行。”"
    if postwar_politics == 'secret':
        $ hide_all_chars()
        "初夏晚风拂过书房窗棂，车夫躬身递上归还文书，指尖微颤。他退后半步，目光游移，似有难言之隐。"
        $ hide_all_chars()
        "“大人，”他低声问道，“日后若遇军方强征，这收据……该呈给谁？”"
    if postwar_politics == 'parish':
        $ hide_all_chars()
        "初夏的热浪透过石窗渗入教区档案室，空气里弥漫着陈旧羊皮纸与汗味混合的气息。教区书记躬身呈上名册，指尖颤抖地指向两栏数据。旧户已依令分发救济，而新抵难民仍滞留门外，等待补录。"
        $ hide_all_chars()
        "你接过卷宗，目光扫过那些未登记的陌生姓名，墨迹尚湿。修士适时递来下一批证明，眼神警惕地扫视四周，提醒委员会监督之严。"
    if postwar_politics == 'joint':
        $ hide_all_chars()
        "初夏的蝉鸣透过石窗缝隙渗入教区书房，空气凝滞着陈旧羊皮纸与墨水的味道。你指尖轻抚过粗糙的纸面，目光在村代表与教区书记之间游移。"
        $ hide_all_chars()
        "那户难民的名字终于被补入名册，书记推了推单片眼镜，语气平淡却不容置疑。"
        $ hide_all_chars()
        "“既已核实，便依例安置。”书记合上厚重的账簿，发出沉闷声响。村代表躬身退下，脚步轻快，仿佛卸下了千斤重担。你看着那行新添的墨迹，心中并无轻松之感。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“这仅是开始，并非解脱。”"
        $ hide_all_chars()
        "你低声自语，声音淹没在翻动书页的沙沙声中。圣光的阴影依旧笼罩庭院，核名虽毕，枷锁未断。"
    if postwar_politics == 'hear':
        $ hide_all_chars()
        "初夏的暖阳透过斑驳的窗棂，洒在粗糙的木桌上。你翻开那份刚拟好的暂住书据，墨迹未干。老住户眉头紧锁，目光警惕地扫过屋内陌生的面孔，手指无意识地敲击着桌面，仿佛在守护最后的底线。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "产权依旧归你所有，这点不容置疑。但这位邻居有权在此暂住至秋收，双方签字为证。"
        $ hide_all_chars()
        "你转向那位满脸风霜的暂住者，语气平和却坚定。旁听的人群中传来低语，有人试图插话要求更多权利，却被你抬手制止。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "这是个案，非通例。其他纠纷仍按旧律审理，莫要混淆视听。"
        $ hide_all_chars()
        "老住户犹豫片刻，终于接过羽毛笔，在纸角签下名字。暂住者长舒一口气，紧绷的肩膀松弛下来。你合上卷宗，目光扫过门外排起的长队，深知这场关于土地与生存的博弈，远未结束。"
    if postwar_politics == 'wards':
        $ hide_all_chars()
        "初夏热浪裹挟着尘埃，你站在临时安置区边缘。简陋棚屋虽简陋，却为流离者提供了遮风避雨之所。一名衣着整洁的原住户拦住去路，眼神警惕而疲惫。"
        $ hide_all_chars()
        "\"这房子是我的，你们不能就这样占着。\"原住户声音颤抖，手指指向那间狭小的木屋。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "我理解你的焦虑，但临时安置并不改变产权归属。"
        $ hide_all_chars()
        "你从怀中取出卷宗，展开在两人之间。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "请出示地契与纳税记录，我们将依法核实。"
        $ hide_all_chars()
        "原住户愣住，随即从袖中掏出一块磨损的木牌。"
        $ hide_all_chars()
        "\"这是祖传的凭证……\"他低声嘟囔，目光扫过周围挤满的难民。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "我们会公正处理，绝不会侵占合法财产。"
    if postwar_politics == 'appeals':
        $ hide_all_chars()
        "初夏的日光透过高窗洒在橡木桌面上，尘埃在光柱中缓缓浮动。你翻开卷宗，指尖轻触那份泛黄的征用记录。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "关于农具的索赔，双方似乎已达成初步共识。"
        $ hide_all_chars()
        "老农颤抖着双手，将磨得发亮的铁犁模型推至桌案中央，眼神中透着期盼与不安。"
        $ hide_all_chars()
        "“只要归还实物，草民便不再追究。”"
        $ hide_all_chars()
        "你合上账册，目光扫过旁边堆积如山的待核文书，心中权衡着公正与效率的边界。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "既然实物尚在，便依约返还。其余证据缺失者，暂且搁置，待秋后复核。"
    if postwar_politics == 'restitution':
        $ hide_all_chars()
        "初夏微风拂过庭院，你亲手将核实无误的犁铧与镰刀交还农户，他们紧锁的眉头终于舒展。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "这些农具已物归原主，请即刻带回田间耕作。"
        $ hide_all_chars()
        "老农颤巍巍接过铁器，低声嘟囔着对领主的感激，却仍警惕地盯着你身后那口紧锁的黑木箱。"
        $ hide_all_chars()
        "箱中那件双方争执不下的银质圣杯仍封存待查，你并未触碰它，也未提及任何赔偿结清的承诺。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "至于那件争执之物，待查证完毕自会有定论，今日暂且搁置。"
        $ hide_all_chars()
        "你转身离开，留下农户在原地面面相觑，真相的迷雾尚未散去，但秩序已初步恢复。"
    if postwar_politics == 'petition':
        $ hide_all_chars()
        "初夏的热风卷过庭院，征收官将那份印有王室火漆的文书递至你手中。他指着墨迹未干的日期，语气平淡却不容置疑：“春种之粮可延至秋收后补缴，总额不变。”"
        $ hide_all_chars()
        "你接过纸张，指尖触到粗糙的羊皮卷，心中权衡着这短暂喘息带来的利弊。王后的恩准并非无偿，这份记录如同悬顶之剑，提醒着你艾登堡仍需按时履行全部义务。"
    if postwar_politics == 'installments':
        $ hide_all_chars()
        "初夏的微风穿过厅堂，书记躬身呈上各车交接收据。他低声道：“领主大人，本次贡粮已在约定期限内分批送足。”你接过羊皮纸，指尖划过墨迹，确认数目无误。回想春播时调粮的紧张局势，此刻总算尘埃落定。"
        $ hide_all_chars()
        "你提笔将下一次年贡日期记入日历，合上簿册，目光投向窗外繁茂的绿意，心中稍安。"
    if postwar_before["harsh_with_refugees"] and postwar_politics == "hear":
        $ hide_all_chars()
        "寒风卷着枯叶拍打窗棂，屋内烛火摇曳。那男人站在阴影里，手指死死攥着破旧的衣角，指节泛白。他终于从牙缝里挤出名字：“我是埃里克。”声音沙哑，带着长期沉默后的干涩。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "请坐下，慢慢说。"
        $ hide_all_chars()
        "他没动，眼神警惕地扫过你腰间的佩剑，又迅速移开。邻居在门外低声嘀咕：“别信他，他以前害过我们。”那男人听见了，肩膀微微颤抖，却仍向前迈了一步。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "我听着，不评判。"
        $ hide_all_chars()
        "他深吸一口气，目光落在地上那堆发霉的麦袋上：“隔壁占了我家梁柱，修屋的钱……他们不肯出。”语气平淡，却透着绝望的坚持。你注意到他袖口露出的冻疮，那是长期劳作的痕迹。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "我会派人丈量，依律判决。"
    if postwar_before["harsh_with_refugees"] and postwar_politics != "hear":
        $ hide_all_chars()
        "初夏的蝉鸣透过半开的窗棂渗入议事厅，空气中弥漫着陈旧的墨味与焦灼。你指尖轻叩桌案，目光扫过空荡的席位，那里本该坐着那些因你昔日苛待而瑟瑟发抖的难民代表。"
        $ hide_all_chars()
        "同乡中介人躬身低语：“大人，他们仍不敢踏入此门，只愿隔着帘幕传话。”"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "我不强求他们现身，但需知晓他们的诉求。"
        $ hide_all_chars()
        "你示意侍从撤去屏风，仅保留一道纱幔。新的登记册摊开，笔尖悬停，等待那些被恐惧冻结的声音穿透隔阂。"
        $ hide_all_chars()
        "纱幔后传来迟疑的脚步声，一个苍老的声音颤抖着响起：“只求……不再被驱逐。”"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "我记下此言，并承诺给予庇护，直至秋收。"
    if postwar_companion == "share":
        scene bg study with dissolve
        $ hide_all_chars()
        "初夏的微风透过拱窗，卷起桌案上分类整齐的羊皮卷。协作者已将申诉按争议程度归档，核对结果清晰标注于侧边。指尖划过那些关于税赋与地界的争执记录，墨迹未干，条理分明。"
        $ hide_all_chars()
        "你并未抬头，只是静静审视着这份详尽的整理成果，心中权衡着即将落下的裁决。"
        $ hide_all_chars()
        "“这份清单已按您的要求复核完毕，”协作者低声说道，将一枚蜡封印章轻轻推至手边，“有几处边界纠纷需您亲自定夺。”"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "“把最棘手的那几卷单独列出，其余暂且搁置。”"
    else:
        scene bg study with dissolve
        $ hide_all_chars()
        "初夏的蝉鸣透过半掩的窗棂渗入书房，空气中弥漫着陈旧羊皮纸与墨汁混合的气息。你指尖轻抚过那摞未读完的申诉，指尖因长时间握笔而微微泛白。"
        $ hide_all_chars()
        "尽管申请人已在门外静候许久，你仍坚持亲自逐字核查，这份严谨并非固执，而是对真相的敬畏。"
        $ hide_all_chars()
        "侍从端来一杯温热的薄荷茶，轻声道：“大人，您的坚持令众人敬佩。”你并未抬头，目光紧锁在泛黄的卷宗上，笔尖在空白处停顿片刻，随后落下沉稳的字迹。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "这份申诉关乎边境粮仓的亏空，若我不亲自厘清每一笔账目，任何疏忽都可能成为权臣攻击的借口。"
        $ hide_all_chars()
        "你深吸一口气，将第一份卷宗仔细归档，动作从容不迫。门外的等候者虽焦急，却因这份庄重而愈发肃穆，无人敢出言催促，仿佛这沉默本身就是一种无声的秩序。"
    scene bg council_hall with dissolve
    $ hide_all_chars()
    "初夏的暖风穿过艾登堡议事厅的石窗，吹动书记手中那卷泛黄的羊皮纸。他躬身递上名册，低声道：“领主大人，伤亡家属与退役人员的援助名册在此。是现在拨出五十金币，还是先登记待付次序？”"
    $ hide_all_chars()
    "你指尖轻触第一户申请，墨迹未干的字迹映入眼帘，厅内寂静无声，唯有烛火摇曳。"

label postwar_relief_menu:
    $ postwar_phase = "relief"
    menu:
        "拨出50金币，先兑现登记补助" if 'pay' in postwar_options('relief'):
            if postwar_choose('relief', 'pay'):
                $ play_sound("audio/sfx/coin_drop.ogg")
                $ hide_all_chars()
                "你从钱袋中取出五十枚金币，沉甸甸的金属碰撞声在厅堂回响。书记官接过钱款，指尖快速清点，确认无误后展开羊皮卷。他高声念出核定名单上的名字，声音平稳而冷峻，仿佛只是在处理枯燥的账目。"
                $ hide_all_chars()
                "领取者们排成队列，依次上前。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "“务必确保每一笔都记录在案，不可遗漏任何未结清的条目。”"
                $ hide_all_chars()
                "书记官微微颔首，继续引导下一位领取者。大厅内弥漫着一种克制的秩序感，金币的流动暂时安抚了躁动的人心。"
        "公布分期日期，保留周转资金" if 'schedule' in postwar_options('relief'):
            if postwar_choose('relief', 'schedule'):
                $ hide_all_chars()
                "你凝视着羊皮纸上排列整齐的条目，指尖悬停在第一行名字上方。空气凝重，仿佛能听见远处城堡石壁渗水的滴答声。"
                $ hide_all_chars("player_char_img")
                show player_char_img at left with dissolve
                player "先记入此页，待银箱充盈时再逐笔核验。"
                $ hide_all_chars()
                "书记官颔首，提起羽毛笔在旁注栏写下“待核”。他合上册子，目光锐利地扫过你：“切记，次序即权力，莫让贪念乱了阵脚。”"
    if not postwar_relief:
        jump postwar_relief_menu
    return
