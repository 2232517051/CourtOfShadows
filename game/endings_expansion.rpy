## ============================================================
## 结局扩展 - 详细尾声篇
## endings_expansion.rpy
## 五大结局的详细尾声 + 隐藏结局「父与子」
## ============================================================

## 新增变量
default ending_epilogue_seen = False
default epilogue_faith_answer = ""
default epilogue_iron_choice = ""
default father_grave_visits = 0
default chose_honesty_in_prayer = False

## ============================================================
## 尾声入口 - 从各结局跳转到这里
## ============================================================

label ending_epilogue_router:

    $ ending_epilogue_seen = True

    if ending_type == "truth":
        jump ending_truth_epilogue
    elif ending_type == "iron_lord":
        jump ending_iron_epilogue
    elif ending_type == "shadow_king":
        jump ending_shadow_epilogue
    elif ending_type == "holy_guardian":
        jump ending_faith_epilogue
    elif ending_type == "peoples_lord":
        jump ending_peoples_epilogue
    elif ending_type == "borgia":
        jump ending_borgia_epilogue
    elif ending_type == "vassal":
        jump ending_vassal_epilogue
    elif ending_type == "fall":
        jump ending_fall_epilogue
    elif ending_type == "sea":
        jump ending_sea_epilogue
    else:
        return

## ============================================================
## 结局七：附庸领主 - 扩展尾声「附庸的年月」(backlog7)
## ============================================================

label ending_vassal_epilogue:

    scene black with fade
    pause 1.0

    centered "{size=+10}五年后{/size}"

    pause 1.5

    scene bg study with dissolve

    "王都的文书还是每旬一批。你已经练出了本事：扫一眼措辞，就知道这回是例行公事，还是有人在王都替你上了眼药。"

    "书房抽屉里锁着那份协约。你每年开春拿出来读一遍——三条还是三条，一个字没多，一个字没少。"

    "多出来的东西都在纸外面：收税的季度上门，驻军名额的岁末核点，还有王都来客那种打量藩属的眼神。"

    "但艾登堡五年没见过兵灾。半编的守军没打过一仗。这是那个签名换来的另一半。"

    if built_granary:
        "每年两次纳贡，粮从山上那座大粮仓出。仓是满的，账是平的，收税官掂着秤也挑不出错。"

    if famine_prevented:
        "河谷的人每年新麦下来，都先给城堡送两袋。没人组织过这件事——他们记得大旱那年没饿死一个人。"

    "第三年，收税的队伍换了个头目。年轻，佩新剑，进门就说王都定了新规矩，贡额加三成。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "把协约拿来。"

    $ hide_all_chars()
    "你把羊皮纸摊在他面前，一条一条念。念完，把你的印章放在纸边上。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "三条。加征不在里面。要改协约，请王后陛下重新用印——在那之前，贡额照旧。"

    "年轻人的手在剑柄上放了一会儿，又拿开了。"

    if rel_captain >= 40:
        $ hide_all_chars()
        "他往你身后看了一眼。雷恩站在门边，一身王后册封的守备队长制服，一个字没说。"

        "制服是王后的。站的位置是你的。"

    "「……照旧。」他收起文书走了。第二年，贡额没变。"

    if rel_aldric >= 50:
        "那天晚上奥尔德里克说，城里人在传这件事，越传越像戏文。"

    "你没觉得自己做了什么了不起的事。你只是把纸上的三条守住了——附庸的日子，能守住的东西就这么多，所以一条都不能让。"

    pause 1.0

    scene bg castle_garden with dissolve

    "花园里母亲的藤蔓爬满了半面墙。孩子们还是叫你领主大人，虽然城门上的旗有两面。"

    "你偶尔会想，那个没签字的自己会过什么日子。想不出来。可能睡得更硬气，也可能睡在土里。"

    scene black with fade

    centered "{size=+8}附庸领主 · 尾声{/size}"
    centered "「史书写艾登堡：纳贡称臣，四境无兵。」"
    centered "「城里的孩子只记得，那些年集市每天都开。」"

    pause 2.0

    return

## ============================================================
## 结局八：艾登堡陷落 - 扩展尾声「城破之后」(backlog7)
## ============================================================

label ending_sea_epilogue:

    if corsair_romance and not marriage_route:
        $ play_music("audio/music/southern_corsair.ogg", fadein=2.0)
        scene bg raven_deck with dissolve

        "三个月后。"

        "你在渡鸦号上有了自己的活——修补铁件、铜扣、锚链上磨坏的环。日出洗甲板，午后修帆绳，黄昏赛琳拿出一壶走私来的酒。"

        show cg_confession_corsair with dissolve
        $ unlock_gallery("cg_confession_corsair")
        "她说你绑的绳结太紧了。你说不紧不放心。她笑了一声没接话。"
        hide cg_confession_corsair with dissolve

        "第三周在一个南方小港补给。码头上有人议论北边的战事——某个边城被围了，又说没有，说是和谈。你听了一会儿，没问那个边城叫什么。"

        "又过了一个月。赛琳从一个中转商手里买到一封信——辗转了四个港口，信封皱得不成样子。字迹你认得。奥尔德里克的。"
        $ play_sound("audio/sfx/letter_open.ogg")

        "信很短。他没有骂你。"

        "城还在。人还活着。末尾一行：'你的信我收了。戒指替你留着。'"

        "你读了三遍。折好，放进口袋——那截绳头旁边。"

        $ hide_all_chars()
        show corsair_img at right with dissolve

        corsair "谁的？"

        "你说了奥尔德里克的名字。赛琳想了想。"

        corsair "就是那个眼睛很沉的老头？"

        "你点头。"

        corsair "他能撑住。"

        "她说这话的时候看着海面，像在看天气。"

        if rel_corsair >= 80:
            "那天晚上你睡不着。她也没睡。你伸手握住她编绳的手——绳结硌在掌心中间。"

        hide corsair_img with dissolve

        $ hide_all_chars()
        "渡鸦号继续向南。赛琳说前面有个群岛，岛上的人不问来路。"

        "你说好。"
    else:
        $ play_music("audio/music/harbor_waves.ogg", fadein=2.0)
        scene bg tideport_harbor with dissolve

        "两个月后。第二条船，第三条船。"

        "你从一个港换到另一个港，靠修补铁器和打零工过活。"

        "船员叫你「北佬」。你没纠正。"

        "你的手越来越粗。口音还在——偶尔有人问你是不是贵族出身。你说不是。"

        "某个南方小港靠岸补给。码头上有人说北边在打仗，又有人说在和谈。你分不清真假。"

        "有一天遇到一个北方来的皮货商。你走过去，又退回来，再走过去——艾登堡还在吗？"

        "商人说好像听过那名字。说没打起来，有个管事的很能干，两边都拦住了。「叫什么里克来着……」他挠了挠头，没想全。"

        "你说谢谢。走出几步的时候眼睛酸了一下。海风很大，吹一吹就过去了。"

        "后来你在一座不知名的海港城落了脚。找到一间招短工的铁匠铺。"

        "铁匠看了看你的手——没有茧。但还是让你留下了。"

        "你住在铺子后面的阁楼上。窗户朝海。夜里能听见浪打堤坝的声音。"

        "你用第一个月的工钱买了一套旧工具。锤子、钳子、磨石。夜里擦这些东西的时候，你会想起一些事情。然后不想了。"

        "你没有给任何人写信。不知道写给谁，也不知道该说什么。"

        "你只是活着。像一枚掉进大海的金币——还值那个价，但没人来兑。"

    return


label ending_fall_epilogue:

    scene black with fade
    pause 1.0

    centered "{size=+10}那年冬天{/size}"

    pause 1.5

    scene bg castle_exterior with dissolve

    "大火烧了三天。第四天下了雪，把没烧完的也压熄了。"

    "王后军没有留驻——一座烧过的边城，对王都不值一个营的军饷。男爵军装满大车就走了。"

    "两面旗都没有升起来。艾登堡第一次不属于任何人。"

    if built_watchtower:
        "城破前夜，北岗望楼的烽火亮了最后一次。守楼的人没等到回令就点了火——那半个时辰，让南城两条街的人出了城。"

    if famine_prevented:
        "出逃的人往河谷去。村子开了门，一家分几个，草棚挤一挤总有地方。"

        "没人说原因。大旱那年的账，河谷人自己记得。"

    if rel_captain >= 40:
        "后来的说法是，有个老兵带着十几个残卒，护着难民走完了去西谷的最后一段路。有人说他戴着队长的肩章，也有人说没看清。"

    if elena_romance:
        "还有人提过，西谷的岔路口站着一个灰斗篷的女人，见人就指那条能走的道。天亮之前她就不在了。没人知道名字。"

    pause 1.0

    "开春的时候，有几户人回来了。他们在城墙根下翻地、下种，就像墙还立着的时候一样。"

    "庄稼不管旗子。"

    scene black with fade

    centered "{size=+8}艾登堡陷落 · 尾声{/size}"
    centered "「史书只有一行：是年春，边城艾登堡废。」"
    centered "「领主的名字，抄书的人没有写。」"

    pause 2.0

    return

## ============================================================
## 结局六：毒药公爵 - 扩展尾声「公爵府的最后一冬」
## (批31: 高投入隐藏向结局收尾最短, 补一段与主线结局同规格的尾声)
## ============================================================

label ending_borgia_epilogue:

    scene black with fade
    pause 1.0

    centered "{size=+10}许多年后{/size}"

    pause 1.5

    scene bg study with dissolve

    "公爵府的规矩，京城里人人都背得出。"

    "膳房上三道锁，钥匙分在三个互不相识的人手里。每道菜先过银针，再喂狗，最后由试毒的仆人当面吃下一勺。"

    "没人觉得这些规矩过分。活得久的人都懂——公爵府的规矩，就是公爵还活着的原因。"

    "清单已经很多年没有添过新名字了。"

    "不是你收手了。是没有人再站到需要上清单的位置上。想反对你的人，会先被他的同僚劝住——劝不住的，他的家人会替你劝。"

    "到了这个地步，你甚至不用再做什么。"

    if rel_aldric >= 50:
        "有年春天，城郊老宅的家仆来报丧。奥尔德里克走得安静，床头摆着他妻子的画像，和一盆刚分栽的花苗。"

        "你把那盆花苗移进了母亲的花园。它活了。"

    if elena_romance:
        "艾琳娜再没有回来。只有一年冬天，府上收到一个没有署名的小包裹——一把晒干的药草，是能解三种常见毒的那种。"

        "你把它锁进抽屉。没用过，也没扔。"

    "弗雷德里克王每年冬至来一次。他是这座府里唯一不用报备的客人。"

    "他也老了。当年在月光花园里跟你谈「公平的王国」的年轻人，如今两鬓也白了。"

    $ hide_all_chars("prince_img")
    show prince_img at left with dissolve
    prince "公爵。今年的雪比往年大。"

    hide prince_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "陛下该多带些人来。路上不太平。"

    hide player_char_img
    $ hide_all_chars("prince_img")
    show prince_img at left with dissolve
    prince "全国最太平的，就是来你府上这条路。谁敢在这条路上动手？"

    $ hide_all_chars()
    "他说这话的时候，没有笑。"

    "喝完第三盏茶，他起身告辞。走到门口，他停了一下。"

    $ hide_all_chars("prince_img")
    show prince_img at left with dissolve
    prince "我年轻的时候说过，要建一个公平的王国。"

    prince "现在史官说我做到了。可我知道——它公平，是因为不肯公平的人都死了。"

    hide prince_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "陛下觉得，这两者有分别吗？"

    $ hide_all_chars()
    "他没有回答。门外的雪光照进来，他的影子在门槛上停了一会儿，然后走了。"

    pause 1.0

    "最后那个冬天来得早，十一月就落了头一场雪。"

    "你让人把炉火烧旺，然后遣开了所有仆人。"

    "你从暗格里取出那份清单。纸已经脆了，最早的名字是二十多年前写下的。"

    "你把它放进炉火。名字一个接一个卷起来，变黑，碎掉。"

    "没有人知道这件事。就像没有人知道清单上一半的死因。"

    "烧完清单，你坐回窗前。母亲花园里的狼毒草被雪盖住了，只露出几个深紫色的尖。"

    "你想起很小的时候，母亲在那个花园里教你认药草。她说这一株碰不得，那一株能救命。"

    "你都记住了。你这一辈子，记性一直很好。"

    scene black with fade

    centered "{size=+8}毒药公爵 · 尾声{/size}"
    centered "「史书写他：辅佐两朝，谨慎恭肃，殁于冬。」"
    centered "「关于毒药，一个字也没有。」"

    pause 2.0

    return

## ============================================================
## "决定后的夜" 共用呼吸段 — 北城反馈"终章稍微有点赶了"修复
## (2026-05-11)
##
## 玩家原话: "氛围没得说, 绝大部分时间都很到位, 除了终章稍微有点赶了"
## 诊断: chapter5.rpy:1773 "我已经做出了决定" → menu → 一句台词 → 直接
##       jump 到 ending label, 选择到结局展开之间没有情绪沉淀.
## 修法: 5 个主结局 + borgia menu 分支 jump 前 call 这个共用 label,
##       插一段"大厅散去→城墙独处→一夜→天明回到大厅"的呼吸段.
## ============================================================

label ending_decision_pause:

    $ hide_all_chars()
    $ play_music("audio/music/sad.ogg", fadein=2.0)
    scene black with dissolve

    pause 1.2

    "话音落下之后， 大厅里有那么一刻什么声音都没有。"

    "然后是椅子摩擦地面的声音， 铠甲的低响， 一两声压低的咳嗽。"

    "他们一个接一个地出去了——奥尔德里克留到最后， 替你把烛台拨了拨， 然后也走了。"

    "门关上的瞬间， 大厅的空气重新变冷。"

    scene bg castle_exterior_night with dissolve

    "你独自走上了城堡最高的那段城墙。"

    "夜风从北方来。 比白天里的风冷得多， 也安静得多。"

    "脚下是艾登堡——每一扇还亮着的窗里， 都坐着一个等你做完决定的人。"

    "远处是黑暗——北方某个地方， 男爵和王后的军队也在他们各自的火堆边等着天亮。"

    pause 1.0

    if elena_romance:
        $ hide_all_chars("elena_img")
        show elena_img at right with dissolve
        elena "我猜你会一个人上来。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你怎么知道？"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at right with dissolve
        elena "因为我也想一个人上来——但既然你先上来了， 那就两个人吧。"

        $ hide_all_chars()
        "她在你身边站定。 没有再说什么。"

        "你也没有。"

        "两个人就这样并排看着北方， 看了很久。"

    elif marriage_route:
        $ hide_all_chars("ingrid_img")
        show ingrid_img at right with dissolve
        ingrid "母亲让我捎句话——北境的兵已经到位了。"

        hide ingrid_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你大老远上来，就为了带句话？"

        hide player_char_img
        $ hide_all_chars("ingrid_img")
        show ingrid_img at right with dissolve
        if marriage_warm:
            ingrid "不全是。我想看看你做大决定时是什么样子。"
        else:
            ingrid "盟约里写着，议会有权知道你的动向。我来履约。"

        $ hide_all_chars()
        "她和你并排站着，看向北方那条她长大的盐路。你们没再说话。"

    ## 赛琳(外章 · 南境)。她与艾琳娜互斥(chapter4.rpy:2532), 但此前在第五章和八个结局里
    ## 一个字都没有 —— 玩家为她拒掉了艾琳娜, 然后她四章零字、八个结局零收尾。
    ## **她不能像艾琳娜/英格丽那样上城墙**: 潮汐港离艾登堡四天山路 + 五天水路, 她是海上的人,
    ## 而这场仗在内陆。所以她的"在场"靠随身那截渡鸦号的缆绳死结; 而 fall 线(玩家拿她的港
    ## 换了自己的盐路特许)用**同一个位置的空缺**来讲 —— 绳结不在了。
    elif corsair_romance:
        $ hide_all_chars()
        if southern_outcome == "fall":
            "风从南边来。你转了个身，背对着南边。"

            "口袋里以前有截缆绳头。渡鸦号上的。你不记得什么时候弄丢的——也许没丢，也许是自己扔的。"

            "南边没什么好看的了。港没了，公会散了，渡鸦号最后出港的消息是路过的盐商随口提的。你没追问。"

            "明天那帮人会从北门进来。你得想这个。"

            "你把手从口袋里抽出来。空的。"

            "城墙底下有人喊了一嗓子，催搬箭的快点。你没低头看。"
        else:
            "风从南边来。你在城墙上站了一会儿，发现自己没看北边的敌营，一直在看南边。"

            "艾登堡看不见海。四天山路，五天水路。你不是没算过。"

            "口袋里那截缆绳头硌着大腿根。渡鸦号上剪下来的，她塞给你的时候什么也没说。打了个死结，意思是不散。"

            "你没拿出来。也没必要。它在那就行了。"

            "明天的事翻来覆去想了二十遍。再想也想不出新花样。"

            "南风干冷，带着山那边的土腥气。到不了海。"

            "你站着。看南边。城墙底下有人在搬最后一批箭。"

    elif rel_aldric >= 50:
        $ hide_all_chars("aldric_img")
        show aldric_img at right with dissolve
        aldric "老朽找了您半个时辰。"

        hide aldric_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "为何还不睡？"

        hide player_char_img
        $ hide_all_chars("aldric_img")
        show aldric_img at right with dissolve
        aldric "您的父亲， 在做出每一个艰难决定之前， 也喜欢上这段城墙。"

        aldric "我那时陪过他几次。"

        aldric "今晚， 我陪您一次。"

        $ hide_all_chars()
        "他没有再多说一个字， 也没有走开。"

        "你没有让他走。"

    else:
        "你没有叫任何人陪你。 这种夜， 应该一个人过。"

        "你想了很多事。 也想了很多人。"

        "你想起父亲。 想起母亲。 想起那个让你站到这里来的全部理由。"

        "想得太久， 远处天边已经有一线白。"

    pause 1.0

    scene bg great_hall with dissolve

    "天快亮的时候， 你回到大厅。"

    "桌上的烛火已经燃了一半。 地图上的标记你看了又看。"

    "不论明天之后这片土地会变成什么样——"

    "至少， 你已经做完了你能做的所有准备。"

    pause 0.8

    scene black with dissolve

    pause 0.6

    return


## ============================================================
## 结局一：真相之路 - 扩展尾声
## The Truth Seeker Epilogue
## ============================================================

label ending_truth_epilogue:

    ## 婉拒首席摄政官任命 → 玩家走 chapter5 truth_humble_epilogue (回艾登堡守护一年四季),
    ## 那段已是完整尾声, 跳过这里整段王都"首席摄政官"扩展, 防叙事冲突.
    if truth_declined_regency:
        return

    scene black with fade

    centered "{size=+10}五年后{/size}"
    centered "{size=+6}新王历五年·春{/size}"

    pause 1.0

    ## —— 第一幕：御前会议 ——

    scene bg throne_room with dissolve

    "五年过去了。"

    "当年那个为父报仇、揭露真相的年轻领主，如今已是整个王国最受信赖的重臣。"

    "公爵——这个王国除国王外最高的爵位，不再只是一个头衔。"
    "它意味着责任、权力，以及无数个不眠之夜。"

    "今天的御前会议上，讨论的是一桩棘手的贸易纠纷。"

    "南方的商会联盟与北方的矿主协会因为铁矿石的定价发生了严重分歧。"
    "双方各执一词，互不相让。如果处理不当，可能引发一场经济危机。"

    if prince_ally and not prince_betrayed:
        $ hide_all_chars("prince_img")
        show prince_img at left with dissolve

        prince "各位爱卿，南北两方的争端拖了三个月。朕要一个了断。"

        $ hide_all_chars()
        "弗雷德里克国王——曾经那个迷茫的王子，如今已成长为一位沉稳的君主。"
        "但在遇到棘手问题时，他依然会习惯性地看向你。"

        $ hide_all_chars("prince_img")
        show prince_img at left with dissolve
        prince "[player_name]公爵，你怎么看？"

        hide prince_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "陛下，臣以为，争端的根子不在价钱——南北两头都蒙着眼睛喊价。"

        player "南方商会不知道北方的开采成本，北方矿主不了解南方的市场行情。"

        player "不如把两边管事的人召到一处，摊开账簿当面对——"

        player "矿上的工钱、路上的脚力、南边的售价，一笔一笔摆在明处——"

        player "那么，合理的价格自然会浮出水面。"

        hide player_char_img
        $ hide_all_chars("prince_img")
        show prince_img happy at left with dissolve
        prince "你总是这样……用真相解决一切问题。"

        "国王笑了。那是一个年轻人对老师的笑——带着敬意，也带着一丝调侃。"

        hide prince_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "真相不能解决一切问题，陛下。但它是解决大多数问题的起点。"

        hide player_char_img
        $ hide_all_chars("prince_img")
        show prince_img at left with dissolve
        prince "好。就照公爵的意思办。"

        if prince_mentor_known:

            prince "对了，[player_name]。关于新学院的事——"

            prince "朕决定以西里尔老师的名字来命名。「西里尔学院」。"

            prince "他教会了朕什么是真正的学问。虽然他选择了错误的道路，但他的教诲是真诚的。"

            hide prince_img
            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "西里尔教过臣一句话——学问不认主人。陛下这么做，他不会意外。"

            hide player_char_img
            $ hide_all_chars("prince_img")
            show prince_img at left with dissolve
            prince "犯了最后那一步的错，不等于前面全走歪了。这也是你教会朕的。"

            $ hide_all_chars()
            "你微微颔首。五年前的那些事——背叛、阴谋、真相——如今都成了历史的一页。"
            "但你还记得。一桩一桩，全记得。"

        hide prince_img with dissolve

    else:
        "摄政委员会的会议厅里，七位委员正襟危坐。"
        "你坐在首席的位置——首席摄政官，这个王国实际上的最高决策者。"

        "没有国王。王位空悬已经五年了。"
        "有人说应该尽快选立新君，有人说摄政委员会运转良好，何必多此一举。"
        "你没有参与那些争论。你只做一件事——让这个国家变得更好。"

        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "南北争端，根子是一笔糊涂账。"
        player "我提议召南北两边管事的人到一处，成本和利钱当面对清。"
        player "账摊在台面上，手脚干不干净一目了然。"

        $ hide_all_chars()
        "委员们纷纷点头。五年来，你用「透明」二字治理这个国家，成效有目共睹。"
        "伸手的官少了，交税的铺子多了，集市上骂朝廷的声音也小了些。"

        "散会后，一位年长的委员走到你身边。"
        narrator "「首席大人，有件事我一直想说——您治国的方式，和当年的老领主很像。」"
        "你没有回答，只是点了点头。"
        "你比谁都清楚，这条路上的每一步，都踩在父亲留下的影子上。"

    "会议结束后，你独自站在窗前，看着王城的街道。"

    "街上人来人往，商贩吆喝，孩子嬉闹。"
    "和平——这个词在五年前还遥不可及。"
    "现在，它就在眼前。真实而温暖。"

    if elena_romance:
        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve

        elena "又在发呆了？"

        "一只温暖的手搭上你的肩膀。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "想事情而已。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "嗯。「想事情」是你的老毛病了。会议开完了？"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "嗯。贸易纠纷的事，基本有方案了。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "我知道。我的人已经把南方商会的底牌查清楚了。"
        elena "他们声称的「运输成本暴涨」是假的。实际上是商会会长私吞了差价。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "……你什么时候查的？"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "你开会的时候。"

        $ hide_all_chars()
        "你苦笑着摇头。当年在暗巷里替你递消息的姑娘，如今管着半个王国的眼线。"
        "也是你的妻子。"

        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "怎么，不高兴我先斩后奏？"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img happy at left with dissolve
        player "不。我高兴的是——我永远不用担心被人蒙在鼓里。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "那是当然。"

        "她沉默了一会儿。"

        elena "我父亲——你帮我查到了那条线。"

        "她的声音很轻，像是怕惊动什么。"

        elena "汉斯，那个酒窖管事——和我父亲死在同一年，用的是同一种毒药。"

        elena "我们家不算什么显赫的贵族，父亲也不是什么大人物。但那些被「暮色之露」夺去性命的人——都在同一份名单上。"

        elena "这五年里，我把那份名单上的每一个名字都核对完了。"

        elena "再没有第二个家庭，因为偶然瞥见不该看的东西，在沉默里慢慢死去。"

        "她转过头看你，眼底有一种你从未见过的平静。"

        elena "这是真相能给人的——我父亲生前没等到的——一个交代。"

        $ hide_all_chars()
        "你点了点头。这是你五年前没敢承诺、却终于做到的一件事。"

        "她靠在你肩上，看着窗外的夕阳。"

        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "五年了。你不觉得累吗？"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "累。但值得。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "嗯。值得。"

        $ hide_all_chars()
        "从暗巷到王宫，五年了，她一直在你旁边——只是站的位置换了。"
        "她的手握得有点紧——你感觉得到她指尖的薄茧。"

        hide elena_img with dissolve

    elif marriage_route:
        hide player_char_img
        $ hide_all_chars("ingrid_img")
        show ingrid_img at left with dissolve
        ingrid "南方商会的事，议会那边收到风声了。"

        hide ingrid_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你的人比我的信使还快。"

        hide player_char_img
        $ hide_all_chars("ingrid_img")
        show ingrid_img at left with dissolve
        ingrid "盐路上跑商的人，眼睛和耳朵都比信使多。这是嫁妆的一部分，你早该习惯了。"

        $ hide_all_chars()
        "五年过去。北疆议会的渡鸦旗，如今和你家族的金鹰挂在同一座大殿里。北境的盐路再没断过，议会的卫队成了王畿以南最可靠的一支。"

        if marriage_warm:
            $ hide_all_chars("ingrid_img")
            show ingrid_img at left with dissolve
            ingrid "当年我以为我嫁的是一桩买卖。"
            ingrid "结果买卖谈着谈着，成了日子。我母亲到现在都没想明白这是怎么回事。"
            $ hide_all_chars()
            "你没解释。有些账，本来就不是用来算清的。"
        else:
            "你和英格丽各有各的算盘，却也各守各的承诺。盟约稳固，北境太平。这桩婚事没给你一个温情的故事，却给了你半壁江山的安稳。"

        $ hide_all_chars()

    else:
        "你一个人站在窗前，看着夕阳一寸一寸沉入城墙的轮廓后面。"

        "五年了。从一个被命运推上棋局的年轻人，到如今王国的柱石。"

        "有人问过你，这一路走来，最大的遗憾是什么。"

        "你没有回答。"

        "夕阳的余晖洒满了空旷的走廊。你转过身，走向书房。"

        "明天还有很多事要做。这个国家不会因为你的沉思而停下脚步。"

    ## —— 第二幕：父亲的坟前 ——

    scene black with fade

    centered "{size=+8}秋·艾登堡{/size}"

    scene bg forest_path with dissolve

    "深秋时节，你踏上了回乡的路。"

    "艾登堡的树叶已经变成了金色和红色，铺满了山间的小路。"
    "空气中弥漫着泥土和落叶的气息——这是家的味道。"

    "你没有骑马，没有带随从。只有一个人陪着你。"

    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve

    $ hide_all_chars()
    "奥尔德里克。"

    "七十多岁的老管家，白发苍苍，背已微驼。"
    "但他坚持要陪你走这段路。"

    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "领主大人……不，公爵大人。您走慢些。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "奥尔德里克，叫我名字就好。"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "那……可不行。规矩不能乱。"

    $ hide_all_chars()
    "你笑着摇头，放慢了脚步。"

    "小路尽头，是一座简朴的墓碑。"
    "墓碑上没有华丽的雕刻，只有几行端正的字："

    centered "{size=+4}艾登堡领主 卡尔·冯·艾登之墓{/size}"
    centered "忠诚、正义、不屈"

    "你在墓前站定。风吹过墓碑上的苔藓，带来泥土和青草的气味。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "父亲。"

    player "我又来看你了。"

    player "五年了。很多事情都变了。"

    player "当年你用生命守护的真相，终于大白于天下。"

    player "那些害你的人——有的伏法了，有的逃走了，有的……已经不在了。"

    player "但正义实现了。你的名字被刻在了王国的功勋碑上。"

    player "我做到了，父亲。"

    "秋风吹过，树叶沙沙作响。像是远方传来的低语。"

    player "我现在是公爵了。听起来很了不起，对吧？"

    player "但说实话……有时候我觉得自己还是当年那个站在你书房门口、什么都不懂的孩子。"

    player "我常常想——如果你还在，你会怎么做？你会做出怎样的选择？"

    player "但我知道……你已经做出了选择。你选择了真相。"

    player "我继承了你的选择。这就够了。"

    $ hide_all_chars()
    "你从怀中取出一封信——那是多年前从父亲书房里找到的最后一封家书。"
    $ play_sound("audio/sfx/letter_open.ogg")
    "信纸已经泛黄，字迹却依然清晰。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "你在信里说，「最重要的不是你拥有什么，而是你守护什么。」"

    player "我一直记得。"

    "你把信轻轻放在墓碑前，用一块小石头压住。"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img sad at left with dissolve
    aldric "领主大人……"

    "你转过头，看到老管家的眼里满是泪水。"

    aldric "老领主……会为您骄傲的。"

    aldric "老朽跟了您的父亲三十年，又跟了您五年。"

    aldric "这辈子……值了。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "奥尔德里克……"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img happy at left with dissolve
    aldric "不过……"

    "老管家用袖子擦了擦眼睛，露出一个有些不好意思的笑容。"

    aldric "这大概是老朽最后一次陪您来了。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "……什么意思？"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "腿脚不行了。大夫说，明年春天可能就走不了远路了。"

    aldric "但没关系。该看的都看到了。该陪的都陪到了。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img sad at left with dissolve
    player "奥尔德里克，你……"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "大人，不用难过。人总有这一天的。"

    aldric "能看到您成为今天的您——这已经是最好的结局了。"

    $ hide_all_chars()
    "你没有说话。你只是上前一步，紧紧握住了老管家的手。"

    "那双手——曾经为你准备早餐、为你整理衣冠、在你彷徨时拍着你肩膀的手——"
    "如今枯瘦如柴，但依然温暖。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "奥尔德里克。谢谢你。"

    player "谢谢你为这个家做的一切。"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img sad at left with dissolve
    aldric "……领主大人。"

    $ hide_all_chars()
    "老管家再也忍不住，佝偻着身子，默默哭了起来。"

    "秋风卷着落叶，在你们周围轻轻旋转。"

    hide aldric_img with dissolve

    ## —— 第三幕：真相的代价 ——

    scene bg study_night with dissolve

    "夜深了。你回到艾登堡，坐在父亲曾经的书房里。"

    "书架上的书比五年前多了三倍。你在这里读过无数份报告、批复过无数道文书。"
    "但今晚，你只是坐着。"

    "桌上放着一封刚送到的急件——来自东方边境的情报。"

    "一个新兴的帝国正在东方崛起，他们的军队已经吞并了三个小国。"
    "下一个目标……可能就是你的王国。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "……"

    "你展开地图，看着东方那片巨大的阴影。"

    player "和平从来不是永恒的，对吗？"

    player "五年前，我以为揭露真相就是终点。"

    player "但真相只是一扇门。门后面，永远有新的问题等着你。"

    $ hide_all_chars()
    "你站起身，走到窗前。"

    "远处传来守夜人换岗的脚步声，铁器上凝了一层露水。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "真相的代价从未停止。"

    player "但我已经不害怕了。"

    player "明天我还有事要做。"

    if prince_ally and not prince_betrayed:
        $ hide_all_chars()
        "你回到书桌前，提起笔，开始给弗雷德里克国王写信。"

        "信的开头是——"

        centered "「陛下，东方有变。但请勿惊慌。」"
        centered "「真相是我们最好的武器。而我们——永远不会放下它。」"
    else:
        "你回到书桌前，提起笔，开始给摄政议会写信。"

        "信的开头是——"

        centered "「诸位大人，东方有变。但请勿惊慌。」"
        centered "「真相是我们最好的武器。而我们——永远不会放下它。」"

    "窗外，月亮渐渐隐入云层。"
    "但你知道——它明天还会升起来。"


    ## ── 真相的代价 ──

    "真相公布之后，每一个人都必须面对它带来的后果。"

    "男爵的命运交给了法庭。"

    if baron_peace_path:
        "他曾在调查中提供过协助——也许是出于良心，也许是出于自保。但法庭认定这足以构成减刑的理由。"
        "他被流放而非处刑。一艘小船载着他驶向南方的海岸。他回头看了一眼——那是他最后一次看到这片土地。"
    else:
        "他以共谋罪和叛国罪被起诉。证据确凿，无从辩驳。"
        if prince_ally and not prince_betrayed:
            "法庭的审判持续了三天。最终的判决交给了弗雷德里克国王。你不知道结果——但该知道的，他们都知道了。"
        else:
            "法庭的审判持续了三天。最终的判决交给了摄政议会。你不知道结果——但该知道的，他们都知道了。"

    "真相公开之后，暗百合也没能躲过清算。"

    if dark_lily_joined:
        "你为它说了话。你告诉法庭，暗百合曾在揭露真相的过程中提供过关键帮助。"
        "功过相抵。法庭要求它公开化、接受监管。不再有暗号和面具——但那份对正义的追求，被允许在阳光下继续。"
    elif dark_lily_destroyed:
        "它已经不存在了。连名字都没人再提。"
    else:
        "真相的曝光连带揭开了暗百合的全部秘密——联络网、藏身点、成员名册。"
        "它被迫解散。但如果一个不再需要暗影的世界真的来了——那也许正是暗百合当初想要的。"

    "雷恩留在了艾登堡。审判、清算、改制——这些都不关他的事。"

    "他说过一句话，后来在军中传开了：「谁当政我不管，城墙上的岗，一班都不能空。」"

    if rel_captain >= 60:
        "你把城防的印信正式交到他手上。十二年前他被人从北方的雪地里抬回来，如今整座城的墙都归他守。"

    scene black with fade

    centered "{size=+8}真相之路 · 尾声{/size}"
    centered "「这条路走了就不能回头。」"
    centered "「你走到了头。」"

    pause 2.0

    ## ── 隐藏结局触发：父与子 ──
    ## 条件: truth 完整路线 (知死因 + 真凶 + 密信) + 高忠诚 (rel_aldric >= 60)
    ## 即"做满了真相该做的所有事 + 老管家深度认同"才触发, 表达"父亲终于可以告别"
    if (not truth_declined_regency
            and father_poisoned_known
            and father_murder_mastermind_known
            and father_letters_found
            and rel_aldric >= 60):
        jump ending_father_son_epilogue

    return

## ============================================================
## 结局二：铁腕领主 - 扩展尾声
## The Iron Lord Epilogue
## ============================================================

label ending_iron_epilogue:

    if self_rule_declared:
        jump ending_iron_self_rule_epilogue

    if not iron_postwar_policy or prince_pact_honored or iron_postwar_policy == "clemency" or resist_route:
        jump ending_iron_epilogue_protective

    scene black with fade

    $ play_music("audio/music/throne.ogg", fadein=2.0)

    centered "{size=+10}同年冬{/size}"
    centered "{size=+6}王历二十七年·冬{/size}"

    pause 1.0

    ## —— 第一幕：铁之阅兵 ——

    scene bg iron_parade_winter with dissolve
    $ unlock_gallery("bg_iron_parade_winter")

    "寒风凛冽。旌旗猎猎。"

    "五千名常备军整齐列阵。步兵居中，弓手与骑兵分列两翼，铠甲在冬日的阳光下闪烁着冷光。"
    "他们是这个王国最精锐的成建制军团——艾登堡北境军。"

    "而你，站在检阅台上，俯视着这支你亲手缔造的力量。"

    "五年前，你选择了铁与血的道路。"
    "五年后，你已是这个王国最令人畏惧的军事领主。"

    "没有人敢挑战你的权威。没有人敢在你的领地上越雷池一步。"
    "你的名字在边境之外也广为流传——不是作为英雄，而是作为一个不可战胜的存在。"

    $ hide_all_chars("captain_img")
    show captain_img at left with dissolve

    captain "大人，阅兵准备就绪。五千名常备军，各营一人不缺。"

    hide captain_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "好。让他们开始。"

    $ hide_all_chars()
    "号角响起。各营依次从检阅台前通过，最后压阵的骑兵踏得大地震动。"

    "每一个士兵都向你行注目礼——眼中带着敬畏，也带着一丝……恐惧。"

    hide player_char_img
    $ hide_all_chars("captain_img")
    show captain_img at left with dissolve
    captain "大人，这是王国有史以来最强大的军队。没有人能撼动我们。"

    hide captain_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "力量不是用来炫耀的。记住这一点。"

    hide player_char_img
    $ hide_all_chars("captain_img")
    show captain_img at left with dissolve
    captain "是！"

    if captain_war_pledge:
        captain "大人。五年前我曾对您立誓——我的命就是您的盾。"
        captain "五年过去了。这面盾还在。而且——比以前更硬了。"

    hide captain_img with dissolve

    $ hide_all_chars()
    "阅兵结束后，你独自走回营帐。"

    "营帐里有一面铜镜。你在镜前站定，看着镜中的自己。"

    "五年前那个青涩的年轻领主，如今已被岁月和战争雕刻成了另一个人。"
    "眼神锐利，嘴角紧抿，脸上带着常年握权者特有的冷峻。"

    "但在某个瞬间——"

    "你在镜中看到了另一张脸。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "……父亲？"

    $ hide_all_chars()
    "不。那不是父亲。"

    "那是你想象中父亲看着你时的表情。"
    "不是骄傲。不是欣慰。"
    "是……失望。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "……"

    "你闭上眼，然后转身离开了铜镜。"

    ## —— 第二幕：外交风云 ——

    scene bg great_hall with dissolve

    "三天后。艾登堡的大厅里迎来了一位特殊的客人。"

    "来自东方拉维尼亚帝国的特使——一个身披华丽锦袍、面带微笑的中年男人。"

    "拉维尼亚帝国。东方最强大的国家。他们的疆域是你的王国的三倍。"

    $ hide_all_chars("queen_envoy_img")
    show queen_envoy_img at left with dissolve
    envoy "久仰大名，公爵大人。拉维尼亚皇帝陛下派我前来，是为了表达友好之意。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "友好？你们的军队刚刚吞并了三个邻国。这就是你们表达友好的方式？"

    $ hide_all_chars("queen_envoy_img")
    show queen_envoy_img at left with dissolve
    envoy "那些小国……不值一提。皇帝陛下感兴趣的，是与贵国建立平等的同盟关系。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "平等？"

    $ hide_all_chars()
    $ hide_all_chars("queen_envoy_img")
    show queen_envoy_img at left with dissolve
    envoy "当然。毕竟在整个西方，只有您的军事力量值得我们尊重。"

    envoy "您在五年内依靠北境六城的税赋、兵役和军屯，建立了一支五千人的精锐军团。这足以改变地区均势。"

    envoy "皇帝陛下说——「能让铁骑之主成为朋友，远比让他成为敌人更明智。」"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "转告你的皇帝——我对同盟没有兴趣。"

    player "但如果他的军队敢踏入我的国土一步——"

    player "他将会明白「铁骑之主」这个称号不是浪得虚名。"

    $ hide_all_chars()
    "特使的笑容僵了一瞬，随即更深地鞠了一躬。"

    $ hide_all_chars("queen_envoy_img")
    show queen_envoy_img at left with dissolve
    envoy "大人果然如传闻中一样……令人敬畏。我会如实转告陛下的。"

    "特使离开后，大厅安静了下来。"

    if elena_romance:
        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve

        elena "你把他吓坏了。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "这正是我想要的效果。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "……"

        "艾琳娜没有笑。她站在窗边，看着你的眼神和看窗外的雨没什么区别。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "怎么了？"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "你还记得五年前的自己吗？"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "什么意思？"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "五年前，你也会害怕，也会问自己——这样做对不对。"

        elena "但现在……你连一个外交官都要用恐吓的方式来对待。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "这不是恐吓。这是震慑。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "有什么区别？"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "区别在于——震慑可以避免战争。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "……也许吧。但你有没有想过——"

        elena "当所有人都害怕你的时候，你身边还会剩下谁？"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你不是还在这里吗？"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "是。但不是因为你强大。"

        elena "是因为我还记得你害怕的样子。"

        elena "……如果有一天，连你自己都忘了——"

        elena "那权力就真的只是一座空城了。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "……我会记住的。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "嗯。"

        "她转身离开。脚步声在空荡荡的大厅里回响了很久。"

        hide elena_img with dissolve

    elif marriage_route:
        hide player_char_img
        $ hide_all_chars("ingrid_img")
        show ingrid_img at left with dissolve
        ingrid "那个外交官被你吓得话都说不利索。"

        hide ingrid_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你觉得我做得过分了。"

        hide player_char_img
        $ hide_all_chars("ingrid_img")
        show ingrid_img at left with dissolve
        ingrid "我没这么说。北边的人用刀子讲道理，比你这个吓人多了。"
        ingrid "我只提醒你一句——让人怕你，和让人服你，是两笔账。你现在收的是第一笔。"

        hide ingrid_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "第二笔更难收。"

        hide player_char_img
        $ hide_all_chars("ingrid_img")
        show ingrid_img at left with dissolve
        if marriage_warm:
            ingrid "难，但不是收不了。你要是哪天想试，我陪你算。"
        else:
            ingrid "那是你的账。我只管议会那一份写在纸上的。"

        $ hide_all_chars()
        "她说完就去看北境的军报了。盟约里没写她要替你分担什么，她也不打算多管。"

        hide ingrid_img with dissolve

    ## —— 第三幕：战场纪念碑 ——

    scene bg battlefield with dissolve

    "黄昏时分。你独自来到了五年前那场大战的旧址。"

    "战场早已被荒草覆盖，但一座巨大的石碑矗立在原野中央。"

    "那是你下令修建的——阵亡将士纪念碑。"

    "碑上刻满了名字。密密麻麻，一行接一行。"

    "你走近，用手指轻轻触碰那些刻痕。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "刘易斯……佩恩……莫根……"

    $ hide_all_chars()
    "你认识其中一些名字。他们曾经是活生生的人——有家人，有梦想，有害怕的事情。"

    "如今，他们只是石碑上一个个冰冷的字。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    if iron_battle_outcome == "pyrrhic":
        player "[iron_battle_dead]人。"
        player "[iron_battle_dead]条命。"
    else:
        player "[iron_battle_dead]人。"
        player "[iron_battle_dead]条命。"

    player "换来了和平。但——"

    player "值得吗？"

    $ hide_all_chars()
    "没有人回答你。只有风声。"

    "你在纪念碑前站了很久，直到夕阳完全沉入地平线。"

    "天色暗了下来。你转身准备离开——"

    "突然，你听到了身后传来一阵急促的脚步声。"

    ## —— 第四幕：孩子的恐惧 ——

    scene bg village with dissolve

    "回去的路经过一个小村庄。"

    "你的护卫已经远远跟在后面——你习惯独行，不喜欢被人包围。"

    "村口，几个孩子正在玩耍。他们用木棍当剑，假装骑士互相比武。"

    "一个扎着辫子的小女孩看到了你——或者更准确地说，看到了你胸甲上的艾登堡徽章。"

    "小女孩的眼睛猛然瞪大。她转身就跑，一边跑一边喊——"

    "\"铁血公爵来了！快跑！\""

    "其他孩子也四散而逃，木棍丢了一地。"

    "村庄一瞬间安静了。门窗紧闭。连狗都不叫了。"

    "你站在空荡荡的村口，一动不动。"

    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve

    "奥尔德里克不知什么时候赶了上来。他气喘吁吁，拄着拐杖。"

    aldric "大人……您没事吧？"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "……你看到了吗？"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "……是的。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "那个孩子……她跑了。"

    player "她看到我就跑了。"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "大人……"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "就像看到了怪物一样。"

    "你闭上眼。"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "大人，有句话恐怕会惹您不快，可我不能一直不说。"

    aldric "他们害怕你。就像当年……人们害怕你的祖父一样。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "祖父？"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "老领主——您的父亲——一辈子都在努力让人们忘记他父亲的暴虐。"

    aldric "您父亲说过：「真正的力量不是让人恐惧，而是让人信赖。」"

    aldric "而如今……"

    $ hide_all_chars()
    "老管家没有说完。但你听懂了。"

    "你变成了你祖父的样子。"
    "你的父亲用一生来纠正的错误——你花了五年就重蹈覆辙。"

    hide aldric_img with dissolve

    "你站在村口，身后是一地的木棍和散落的玩具。"

    "夜幕降临。你做出了一个选择——"

    menu:
        "接受这一切。恐惧是秩序的基石。":
            $ epilogue_iron_choice = "accept"

            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "……让他们怕吧。"

            player "恐惧可以维持和平。父亲的仁慈没能保护他——反而害死了他。"

            player "我不会犯同样的错误。"

            $ hide_all_chars()
            "你转身离开了村庄。步伐沉稳而决绝。"

            "身后，一扇窗户悄悄开了一条缝。一双孩子的眼睛从缝隙中看着你远去的背影。"

            "不是敬仰。"
            "是恐惧。"

            "但你已经不在乎了。"
            "或者说——你逼自己不再在乎。"

        "不。这不是我想要的。必须改变。":
            $ epilogue_iron_choice = "change"

            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "……不。"

            player "这不是我想要的。"

            player "我拿起剑，是为了保护他们——不是为了让他们害怕我。"

            $ hide_all_chars()
            "你朝村庄里走去。"

            "你敲开了第一扇门。一个颤抖的农妇打开了门。"

            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "不用怕。我只是……想问问，你们过得好吗？"

            $ hide_all_chars()
            "农妇愣住了。她大概从未想过——那个令人闻风丧胆的铁血公爵会站在她家门口，"
            "用这么温和的语气说话。"

            "\"大人……我们……我们很好……\""

            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "如果有什么困难，可以告诉我。我来这里，不是来吓人的。"

            $ hide_all_chars()
            "那天晚上，你在村子里待了很久。"
            "你听了农民们的抱怨，看了他们破旧的房屋，摸了他们龟裂的手。"

            "你用了五年建立了一支铁军。"
            "也许，是时候花一些时间建立别的东西了。"

            "铁可以打造剑。"
            "但也可以打造犁。"


    ## ── 众人的命运 ──

    "五年过去了。你用铁腕重塑了这个王国。而每一个曾站在棋盘上的人，都有了各自的结局。"

    "王后伊莎贝拉——这个名字如今很少被人提起了。"

    if queen_trust:
        "她曾在关键时刻选择与你合作。你记得这一点。"
        "你允许她带少量随从离开王都，隐居到北方的圣灵修道院。她的余生将在祈祷和沉默中度过——体面，但再无翻身之日。"
    else:
        "她从未打算与你合作，你也不打算给她体面的退场。"
        "她被软禁在王都西塔的最高层。每天有人送饭，每月有人记录她的言行。她可以看到窗外的王国——但再也触碰不到。"

    if ch5_exp_queen_ultimatum == "reject":
        "你曾用沉默回应她的最后通牒。如今，沉默也成了她的日常——没有人再听她说话。"
    elif ch5_exp_queen_ultimatum == "accept":
        "她至今相信你当初是真心接受了她的条件。被自己的判断力背叛，比被敌人击败更令人痛苦。"

    "男爵的处置更为务实。"

    if baron_peace_path:
        "他曾在争端中选择和平路线，这为他保住了领地。但你收走了他的军权，拆散了他的私兵。"
        "一个没有爪牙的猛兽，只能老老实实地替你管理税收和道路。他心里清楚，这已经是最好的结局。"
    else:
        "他的领地被一分为三，分给了三个对你忠心的骑士。冯·哈根家族从男爵降为骑士，世袭荣耀一朝归零。"
        "你偶尔会收到他的请愿书——措辞恭敬，满纸卑微。你从不回复。"

    if ch5_exp_baron_response == "blackmail":
        "你手中的把柄至今仍在。他心里清楚——只要你愿意，那些旧事随时可以公之于众。这让他的每一封请愿书都格外卑微。"
    elif ch5_exp_baron_response == "exploit":
        "他至今不知道，你从他自己写的那封威胁信中读出了军事部署。他的狂妄，反倒成了自己的催命符。"

    "至于王子——一个不再构成威胁的前王储。"

    if prince_ally:
        "他曾是你的盟友。你给了他一座乡间庄园和王族的虚衔。"
        "他在那里养马、读书、偶尔写信给你。信里从不谈政治。你知道那是一种默契。"
    else:
        "你将他流放到了东部边境。那里荒凉贫瘠，远离一切权力中心。"
        "他不得返回王都，终身不得。铁腕之下没有例外——哪怕对王族也一样。"

    "暗百合——这个游走在阴影中的组织，在铁腕秩序下没有容身之地。"

    if dark_lily_joined:
        "你将它改编为你的私人情报机构。换了名字，换了旗帜，但保留了那些最有用的人。"
        "他们不再为理想服务，只为你服务。这是铁腕之下唯一被允许存在的阴影。"
    elif dark_lily_destroyed:
        "你早在五年前就将它连根拔起。如今残余势力被彻底清扫，连那个名字都正在被人遗忘。"
    else:
        "你没有加入它，也没有摧毁它——但你的铁腕秩序挤压了它所有的生存空间。"
        "据说他们转入了更深的地下，苟延残喘。但你不在乎。在你建造的世界里，阴影无处藏身。"

    scene black with fade

    centered "{size=+8}铁腕领主 · 尾声{/size}"

    if epilogue_iron_choice == "accept":
        centered "「剑不会生锈，只要你不停地挥舞它。」"
        centered "「但握剑的手——终有一天会疲倦。」"
    else:
        centered "「铁不仅能铸剑，也能铸犁。」"
        centered "「也许，真正的力量不在于摧毁，而在于重建。」"

    pause 2.0

    return


label ending_iron_self_rule_epilogue:

    scene black with fade
    $ play_music("audio/music/throne.ogg", fadein=2.0)

    centered "{size=+10}北境自立第五年{/size}"
    centered "{size=+6}灰隘停战后的第一个春天{/size}"
    pause 1.0

    scene bg great_hall with dissolve
    "大厅里没有王座。原来领主座位所在的高台被拆平，换成一张能坐下六城代表的长桌。"
    "你仍坐在首席，却不再有人称你为王。盟约写得很清楚：战时统兵，平时议政，三年一推举。"

    if built_granary:
        "墙上的北境地图旁挂着一块旧粮仓木牌。灰隘之战四十天不断粮，靠的不是军神降世，而是每座仓、每条路和每一本没有做假的账。"
    if famine_prevented:
        "大旱时活下来的几个村子，如今负责北线转运。老人们不懂法统，只记得最难那年你和他们吃过一样的稀粥。"

    $ hide_all_chars("captain_img")
    show captain_img at left with dissolve
    captain "盟主，三处关口换防完毕。两千常备军分守各隘，三千轮训民兵已按批次回乡。"
    hide captain_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "伤兵呢？"
    hide player_char_img
    $ hide_all_chars("captain_img")
    show captain_img at left with dissolve
    captain "都进了诊所。阵亡名册也送到各城，没有拿失踪两个字糊弄家属。"
    $ hide_all_chars()

    "去年夏天，山外蛮兵重新结盟。"
    "三万部众分了三路。"
    "一万堵在灰隘正面，一万直奔草场，剩下的拖着家眷牲口，等前头撕开口子好涌进来。"
    "灰隘守军死顶住山口，轻骑从侧翼绕过去，把无人草场上囤的干草烧了个精光。"
    "各城民兵一段一段接力护粮道，十天一换，下来的人回去还能赶上地里的活。"
    "粮车和役夫一刻不停地跑，每回换防都得掐着农时算日子，调度表改了又改，哪个环节卡住都要出事。"
    "打到第七个月，大雪封了北路。"
    "年轻的蛮族首领派人来谈。"
    "五年互市，退兵，交换俘虏，你在帐里签了字。"
    "两座哨堡丢了，所有村镇保住。"
    "守军没有追出山口，留在各隘补仓，轮训民兵陆续回乡。"

    scene bg council_hall with dissolve
    $ unlock_gallery("bg_council_hall")
    "阅兵散了，你回到议事厅。"
    "你把账册翻到支出那几页，铁料、炭薪、粮运，每一项旁边都有六城议会的批注。"
    "工坊的甲胄箭矢管用，但原料和运费逐年涨上去，议会逐项过，一笔一笔地批。"
    "扩城的图纸还压在柜子里，排不上。"
    "眼下养两千常备军守三关已经是最大的开支，三千轮训民兵回了乡赶春播。"
    "今天阅兵站在校场上的只是各营代表，主力还在隘口上没下来。"

    if baron_field_power_broken:
        "冯·哈根男爵没有参加这场阅兵。他在格鲁瓦尔德堡交出了最后两百名私兵，以余生软禁换取家族平安。"
        "他的八百铁骑没有神秘消失：战死、解甲、投奔各城，最后留下三百余人，被拆编进三个边防营，再没有一面黑狼旗能号令他们。"
    elif iron_postwar_policy == "annexation":
        "男爵领已经并入北境盟邦。他的旧部被拆分安置在不同关口，不能再以一家私兵的身份聚集。"

    "你合上账册，把底下王廷来的那沓文书抽出来。"
    "起初他们拒绝承认盟约，商队过境得一批一批去谈路税和通行。"
    "后来蛮兵越过山梁的消息传到南边，王廷的文书措辞从传唤变成了接洽，但始终没有一兵一卒北上。"
    "停战以后，最新一封头一回写了“北境盟邦”四个字，附了一份商路与关卡的初拟条款。"
    "边界通行的争议还剩不少，得一件一件坐下来磨。"

    "你把文书摞好搁回桌角，站起来往外走。"
    scene bg village with dissolve
    "出了城门，沿土路走到村边，界碑还立在那里，碑正面刻着六城纹章。"
    "几个孩子蹲在碑脚下拿石子画格子，见你来了也不躲。"
    "你绕到碑后，读了一遍上面的字：“守土者共治其土。”"
    "父亲若还在，你很想拿今天的账册给他看看。"
    "三年一推举，下次六城代表坐到长桌旁，还会有许多事要问你。"
    "你听着孩子们争论谁踩了线，站了一会儿，便沿原路回了城。"

    scene black with fade
    centered "{size=+8}铁腕领主 · 北境自立{/size}"
    centered "「人心所向，不是天命落在谁头上。」"
    centered "「是烽火亮起时，仍有人愿意站在你的旗旁。」"
    pause 2.0
    return


label ending_iron_epilogue_protective:

    scene black with fade

    $ play_music("audio/music/throne.ogg", fadein=2.0)

    centered "{size=+10}同年冬{/size}"
    centered "{size=+6}王历二十七年·冬{/size}"

    pause 1.0

    scene bg iron_parade_winter with dissolve
    $ unlock_gallery("bg_iron_parade_winter")

    "五千名常备军列在冬日的原野上。步兵方阵前白气一团接一团，侧翼战马的铁甲压着晨光。"

    $ play_sound("audio/sfx/horse_gallop.ogg")

    "号角响过，第一列铁骑从检阅台前驰过。随后是第二列、第三列。地面一直在震。"

    $ hide_all_chars("captain_img")
    show captain_img at left with dissolve

    captain "大人，五千人，一人不缺。北境三处关口也都换完防了。"

    hide captain_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve

    player "留两千守关。其余的人，开春以后轮流回乡。"

    hide player_char_img
    $ hide_all_chars("captain_img")
    show captain_img at left with dissolve

    captain "让他们回去种地？"

    hide captain_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve

    player "仗已经打完五年了。兵不能只会骑马。"

    $ hide_all_chars()

    if prince_pact_honored:
        scene bg great_hall with dissolve

        "弗雷德里克登基已有两年。王都来的信每月一封，有时谈边防，有时只夹一张税表。"
        "他没有收走你的军权。你也没有把五千北境军带进王都。两边都守着当初划下的线。"

        if prince_sister_known:
            "今年第一封私信只有两句话：「她出宫了。她在花园里看了半天落叶。」"
            "你把信折好，压在那枚银质隼鸟徽章下面。"
        else:
            "信末照例没有客套。你把它压在银质隼鸟徽章下面，等奥尔德里克来取。"

    elif prince_ally and prince_pact_status == "conditional":
        scene bg great_hall with dissolve

        "王子的登基仍没有日期。他留在王都主持旧案重审，你握着北方军权。"
        "他的信一年比一年短。最近一封只问了关税，没再问你什么时候前往王都。"

    elif prince_ally:
        scene bg great_hall with dissolve

        "你没有拥立王子，也没有把他赶出王都。他凭那批证据进了王室议会，手里没有兵，但说话终于有人听。"
        "你们偶尔通一封信，只谈边防和税，不谈岔路口。"

    scene bg village with dissolve

    "回城的路经过石桥村。五年前烧塌的屋子已经重建，桥边多了一座磨坊。"
    "几个孩子在路旁拿木棍比剑。看见金鹰旗，他们停下来，让出路，又忍不住盯着骑兵的马。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve

    player "别挡着他们。走慢点。"

    $ hide_all_chars()

    "队伍从村里穿过去。磨坊照常转，铁匠铺里也没停锤。"

    scene black with fade

    centered "{size=+8}铁腕领主 · 尾声{/size}"

    if prince_pact_honored:
        centered "守住北方，也守住盟约。"
    elif iron_postwar_policy == "clemency":
        centered "剑压住了战火，宽赦收住了余波。"
    else:
        centered "王后的军队退了，北方的旗帜留了下来。"

    pause 2.0

    return

## ============================================================
## 结局三：影之王 - 扩展尾声
## The Shadow King Epilogue
## ============================================================

label ending_shadow_epilogue:

    scene black with fade

    centered "{size=+10}五年后{/size}"
    centered "{size=+6}王历二十七年·秋夜{/size}"

    pause 1.0

    ## —— 第一幕：幕后之手 ——

    scene bg throne_room with dissolve

    "王座之上坐着一个你精心挑选的傀儡——哈特伯爵。"

    "他面容和善，声音洪亮，深受百姓爱戴。"
    "一个完美的门面。"

    "而你——站在王座后方的屏风之后，透过镂空的花纹，注视着这一切。"

    "\"哈特伯爵\"向大臣们宣布了新的政令——降低南方省份的赋税。"
    "这个政令是你昨晚写的。哈特只是照本宣科。"

    "大臣们纷纷赞颂伯爵的英明。"
    "没有人知道——这个王国真正的主人，就站在他们身后几步之遥。"

    "会议结束。大臣们鱼贯而出。"

    "你从屏风后走出来。"

    "\"哈特伯爵\"连忙站起，恭恭敬敬地让出了位置。"

    "\"大人。今天的表演……还满意吗？\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "不错。但你在宣读第三条政令时犹豫了一下。下次注意。"

    $ hide_all_chars()
    "\"是，大人。\""

    "你挥了挥手，他退了出去。"

    "空荡荡的王座大厅里只剩下你一个人。"

    "你走到王座前，用手轻轻触碰了一下扶手——但没有坐下。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "坐上去太显眼了。"

    if dark_lily_joined:
        $ hide_all_chars()
        "你转身走向暗门。一条只有你知道的密道通向你真正的「办公室」——"
        "城堡地下深处的暗百合总部。"

        scene bg study with dissolve

        "地下密室里弥漫着潮湿的石灰味。"

        "墙上挂着一张巨大的地图，上面插满了红色和蓝色的小旗。"
        "红旗代表暗百合的据点。蓝旗代表需要监视的目标。"

        "五年来，暗百合的网络已经遍布整个王国——甚至延伸到了邻国。"

        "每一座城市都有你的耳目。每一个权贵的秘密都在你的档案柜里。"
        "商人、贵族、教士、将军——他们的弱点、欲望、恐惧，你全都一清二楚。"

        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "今天的报告。"

        "一个无声无息出现在你身后的黑衣人递上一叠羊皮纸。"

        player "……北方的伯爵夫人与敌国使者秘密接触。把证据保存好，先不动她。"

        player "南方的银行家在走私禁运物资。切断他的供货渠道，让他自己来求我。"

        player "东部边境有一支来历不明的雇佣兵——查清他们的雇主。"

        $ hide_all_chars()
        "你一条一条地下达指令。冷静、精准、毫无犹豫。"

        "整个王国就像一台精密的机器，而你是唯一掌握所有齿轮的人。"

        if lily_double_agent:
            "而你最得意的棋子——是那个双面间谍。"
            "当年你把一个叛徒变成了一枚暗棋。五年来，她在敌我之间穿梭，为你传递了无数改变格局的情报。"
            "没有人知道她的真实效忠对象。包括她自己——也许连她也不确定了。"

    else:
        "你转身走向暗门。一条只有你知道的密道通向你真正的「办公室」——"
        "城堡最深处的秘密情报室。"

        scene bg study with dissolve

        "地下密室的空气沉闷而阴冷。"

        "墙上挂着一张巨大的地图，上面插满了红色和蓝色的小旗。"
        "红旗代表你的情报据点。蓝旗代表需要监视的目标。"

        "五年来，你亲手编织的情报网已经遍布整个王国——甚至延伸到了邻国。"

        "每一座城市都有你收买的线人。每一个权贵的秘密都在你的档案柜里。"
        "商人、贵族、教士、将军——他们的弱点、欲望、恐惧，你全都一清二楚。"

        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "今天的报告。"

        "一个无声无息出现在你身后的黑衣人递上一叠羊皮纸。"

        player "……北方的伯爵夫人与敌国使者秘密接触。把证据保存好，先不动她。"

        player "南方的银行家在走私禁运物资。切断他的供货渠道，让他自己来求我。"

        player "东部边境有一支来历不明的雇佣兵——查清他们的雇主。"

        $ hide_all_chars()
        "你一条一条地下达指令。冷静、精准、毫无犹豫。"

        "整个王国就像一台精密的机器，而你是唯一掌握所有齿轮的人。"


    ## —— 第二幕：爱人的质问 ——

    if elena_romance:
        scene bg palace_garden_night with dissolve

        "午夜。你从密室出来，走进了城堡后面的花园。"

        "暗中，一个身影靠在石柱上。"

        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve

        elena "又是一个不睡觉的夜晚？"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你也没睡。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "因为我在等你。"

        $ hide_all_chars()
        "她转过身。你等眼睛适应了黑暗才看清她的脸。"
        "美丽——但不再像从前那样明亮。有什么东西在她眼底，像一潭深水。"

        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "我有话要对你说。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "说。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "你变了。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "人都会变。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "不是这种变法。"

        "她走到你面前，直视着你的眼睛。"

        elena "五年前，你是一个为了真相可以赌上一切的人。"

        elena "你说过——你不想活在谎言里。你不想成为操纵别人的人。"

        elena "现在呢？"

        elena "你操纵着整个王国。你用谎言编织了一张巨大的网。"

        elena "你变成了你最恨的人。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "……我变成了一个能保护所有人的人。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "保护？你把这叫保护？"

        elena "你连吃饭都要先让人试毒。你连睡觉都要在枕头下藏一把刀。"

        elena "你信任谁？你还信任谁？"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "我信任你。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "……"

        elena "可我不信任你了。"

        "这句话像一把刀。"

        elena "不是因为你做了什么对不起我的事。"

        elena "是因为——我不知道你对我说的哪些话是真的，哪些是……「策略」。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "艾琳娜……"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "你不需要解释。我只是……累了。"

        elena "我陪你走了五年。但我发现——你走的路越来越暗，我已经看不见前方了。"

        "她转身，朝花园深处走去。"

        elena "我不会离开你。但我需要你回答一个问题。"

        elena "你控制了整个王国——但你控制得了你自己吗？"

        "她沿着花园小径走远了，脚步声渐渐被夜虫的叫声盖过。"

        hide elena_img with dissolve

        $ hide_all_chars()
        "你站在花园里，一个人。"
        "月亮很亮。但你的影子很长。"

    elif marriage_route:
        scene bg palace_garden_night with dissolve

        "午夜。你从密室出来，走进花园。英格丽已经在那里，披着一件北境的厚斗篷。"

        $ hide_all_chars("ingrid_img")
        show ingrid_img at left with dissolve
        ingrid "你又一夜没睡。"

        hide ingrid_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你管得越来越宽了。"

        hide player_char_img
        $ hide_all_chars("ingrid_img")
        show ingrid_img at left with dissolve
        ingrid "我管的是议会的盟约稳不稳。你这个样子——吃饭要试毒，睡觉藏刀——撑不了几年。"
        ingrid "我不问你信不信我。我们当初谈的就不是信任，是利益。利益在，盟约就在。"

        $ hide_all_chars()
        if marriage_warm:
            $ hide_all_chars("ingrid_img")
            show ingrid_img at left with dissolve
            ingrid "但我陪了你这几年，多少有点别的。所以我说一句多余的——"
            ingrid "你控制得了整个王国。别到最后，连自己也算计进去。"
            $ hide_all_chars()
            "她替你把斗篷拢了拢，转身回屋。这是你们之间，最接近交心的一次。"
        else:
            "她说完就走了。脚步很稳，没有回头。她从不指望你的真心，所以你的猜忌也伤不到她。这或许是这桩婚事唯一的好处——也是它唯一的冷。"

        $ hide_all_chars()

    else:
        "午夜。你从密室出来，独自走进了花园。"

        "月光很亮。夜风很冷。"

        "你想不起上一次和人说真心话是什么时候了。"

        "你控制着一切——只是很久没跟自己说过一句真话了。"

    if dark_lily_joined:
        ## —— 第三幕：影之传承 ——

        scene bg study with dissolve

        "第二天。密室里来了一个意想不到的访客。"

        $ hide_all_chars("lily_master_img")
        show lily_master_img at left with dissolve

        $ hide_all_chars()
        "暗百合的上一任首领——老影主。"

        "你已经五年没有见过这个人了。"
        "当年是她把暗百合的权力交给了你，然后像影子一样退出了所有人的视野。"

        "如今她再次出现——但已经不是你记忆中的样子了。"

        "她消瘦憔悴，脸色灰白，走路时要扶着墙壁。"
        "曾经那个翻手为云、覆手为雨的影中之主，如今看上去像一阵风就能吹倒。"

        $ hide_all_chars("lily_master_img")
        show lily_master_img at left with dissolve
        lily_master "好久不见了……小影主。"

        hide lily_master_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你怎么来了？"

        hide player_char_img
        $ hide_all_chars("lily_master_img")
        show lily_master_img at left with dissolve
        lily_master "来看看我的继承人。"

        "她环顾四周，看着墙上的地图、桌上的文件、角落里的暗器架。"

        lily_master "做得不错。比我当年强多了。"

        hide lily_master_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你不是来夸我的吧。"

        hide player_char_img
        $ hide_all_chars("lily_master_img")
        show lily_master_img at left with dissolve
        lily_master "不是。我是来……告别的。"

        "她缓缓坐下，喘了好一阵气。"

        lily_master "大夫说我活不过这个冬天。"

        hide lily_master_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "……"

        hide player_char_img
        $ hide_all_chars("lily_master_img")
        show lily_master_img at left with dissolve
        lily_master "别摆出那副表情。我们这行的人，能死在床上就算幸运了。"
        lily_master "我来，是想亲眼确认一件事——"

        lily_master "我选对了继承人。"

        "她看着你，浑浊的眼睛里闪过一丝光。"

        lily_master "我选对了。"

        lily_master "暗百合在你手里，比在任何人手里都强大。"

        lily_master "你做到了我做不到的事——你让这些影子有了章法。"

        hide lily_master_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "我只是做了该做的事。"

        hide player_char_img
        $ hide_all_chars("lily_master_img")
        show lily_master_img at left with dissolve
        lily_master "该做的事……"

        "老影主笑了。那笑容苍老而苦涩。"
        lily_master "你知道吗？我年轻的时候也这么说。"

        lily_master "「该做的事。」这四个字害了多少人，你知道吗？"

        lily_master "包括我自己。"

        hide lily_master_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你后悔了？"

        hide player_char_img
        $ hide_all_chars("lily_master_img")
        show lily_master_img at left with dissolve
        lily_master "后悔？不。后悔是弱者的奢侈。"

        lily_master "但如果能重来……我会选一条有光的路。"

        "她站起来，摇摇晃晃地走向门口。"

        lily_master "小影主。记住一句话——"

        lily_master "影子之所以存在，是因为有光。如果光灭了……影子也就没有意义了。"

        "她没有回头。"

        hide lily_master_img with dissolve

    else:
        ## —— 第三幕：暗影的代价 ——

        scene bg study with dissolve

        "第二天。密室里来了一个意想不到的访客。"

        $ hide_all_chars("aldric_img")
        show aldric_img at left with dissolve

        $ hide_all_chars()
        "你的老师——退休的间谍大师奥尔德里克。"

        "五年前，是他教会你情报战的一切技巧——易容、渗透、散布假消息。"
        "你在他的基础上建立了如今遍布王国的情报帝国。"

        "如今他再次出现——但已经不是你记忆中的样子了。"

        "他消瘦憔悴，脸色灰白，走路时要扶着拐杖。"
        "曾经那个精明干练的间谍，如今看上去风烛残年。"

        $ hide_all_chars("aldric_img")
        show aldric_img at left with dissolve
        aldric "好久不见了……我的学生。"

        hide aldric_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你怎么来了？"

        hide player_char_img
        $ hide_all_chars("aldric_img")
        show aldric_img at left with dissolve
        aldric "来看看我教出来的人。"

        "他环顾四周，看着墙上的地图、桌上的文件、角落里的密码本。"

        aldric "这摊子铺得够大。我当年可没这个手笔。"

        hide aldric_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你不是来夸我的吧。"

        hide player_char_img
        $ hide_all_chars("aldric_img")
        show aldric_img at left with dissolve
        aldric "不是。我来……把该交代的交代了。"

        "他缓缓坐下，喘了好一阵气。"

        aldric "肺里的毛病，大夫说熬不过这个冬天。"

        hide aldric_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "……"

        hide player_char_img
        $ hide_all_chars("aldric_img")
        show aldric_img at left with dissolve
        aldric "别那个表情。干我们这行的，多少人连尸首都找不着——我能躺在床上等死，够体面了。"
        aldric "我来，是想亲眼确认一件事——"

        aldric "我没有看错人。"

        "他看着你，浑浊的眼睛里闪过一丝光。"

        aldric "我没有看错。"

        aldric "你这张网，比我见过的任何一家都严密。"

        aldric "你做到了我做不到的事——你不依靠任何组织，只凭自己的智慧和意志，编织了一张覆盖整个王国的网。"

        hide aldric_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "我只是做了该做的事。"

        hide player_char_img
        $ hide_all_chars("aldric_img")
        show aldric_img at left with dissolve
        aldric "该做的事……"

        "老人笑了。那笑容苍老而苦涩。"
        aldric "我刚入行那年，也把这句话挂在嘴边。"

        aldric "「该做的事。」这四个字害了多少人，你知道吗？"

        aldric "包括我自己。"

        hide aldric_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你后悔了？"

        hide player_char_img
        $ hide_all_chars("aldric_img")
        show aldric_img at left with dissolve
        aldric "后悔？干这行没有后悔的资格，后悔了手就会抖。"

        aldric "但要是能重来一遍……我不想再过这种见不得光的日子了。"

        "他站起来，摇摇晃晃地走向门口。"

        aldric "记住一句话——"

        aldric "干我们这行的，一辈子躲在影子里。可你想想——没有光的地方，连影子都没有。别把光弄灭了。"

        "他没有回头。"

        hide aldric_img with dissolve


    $ hide_all_chars()
    "门关上了。密室里只剩下你一个人。"

    ## —— 第四幕：父亲的信 ——

    "你打开了书桌最底层的抽屉——那里放着一封你从未拆开的信。"

    if dark_lily_joined:
        "那是父亲的遗信。在你继承暗百合的那天发现的。"
    else:
        "那是父亲的遗信。在你开始建立情报网的那天发现的。"
    "你一直没有勇气打开它。因为你知道里面写了什么。"

    "今天，你终于拆开了。"

    "信纸已经泛黄，但父亲端正的字迹依然清晰——"

    centered "「我的孩子：」"
    centered "「如果你读到这封信，说明我已经不在了。」"
    centered "「我不知道你会走上怎样的路。但有一件事我必须告诉你——」"
    centered "「不要走我的路。」"
    centered "「我曾经以为可以用阴影来对抗阴影。」"
    centered "「结果，我变成了阴影的一部分。」"
    centered "「我失去了朋友，失去了信任，最后连自己的命也搭了进去。」"
    centered "「孩子，光明的路也许更难走。但至少——」"
    centered "「你不会迷路。」"

    "你把信放下。"

    "密室里很安静。只有蜡烛在轻轻跳动。"

    if dark_lily_joined:
        hide lily_master_img
    else:
        hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "父亲。"

    player "你说不要走你的路。"

    player "……对不起。"

    $ hide_all_chars()
    "你看了看四周——地图、暗器、密码本、情报卷宗。"

    "这就是你的世界。一个没有阳光的世界。"

    "你走到了你父亲曾经走过的同一条路的尽头。"
    "甚至走得更远。"

    "这是不是一种……悲剧？"

    "还是一种宿命？"

    "你不知道。你只是把信叠好，放回了抽屉。"

    "然后吹灭了蜡烛。"

    "黑暗中，你闭上了眼。"


    ## ── 棋盘上的棋子们 ──

    "你坐在黑暗中，回顾着棋盘上每一枚棋子的位置。"

    "王后伊莎贝拉——她以为自己仍然掌握着这个王国。"

    if queen_trust:
        "她曾信任你，如今她隐约感到有些事情不对。政令总是恰好符合你的利益，反对她的声音总是在关键时刻消失。"
        "她偶尔会在深夜惊醒，觉得自己像一只被丝线牵着的木偶。但她永远找不到那根线——因为那根线，就是她以为的「信任」。"
    else:
        "她从未信任过你，这反而让你的工作更简单。她把所有注意力放在防备明面上的敌人，完全没有意识到真正的操控来自暗处。"
        "她以为自己赢了。这是最讽刺的部分。"

    "冯·哈根男爵——曾经的暗焰首领，如今是你档案柜里最厚的一份卷宗。"

    if baron_peace_path:
        "你没有动他。你让他继续经营他的领地、继续他的小动作。"
        "他不知道的是，他身边的管家、他的信使、甚至他最宠信的副官——都在向你汇报。不声不响地收紧套索，是你最擅长的手法。"
    else:
        "你手里握着足以送他上绞刑架的证据——三份，分别藏在三个他永远找不到的地方。"
        "他知道你有把柄，但不知道有多少。这种恐惧比锁链更有效。他如今是你最听话的棋子，每一步都走在你画好的格子里。"

    "弗雷德里克王子——在你所有的棋子中，他是最好用的一枚。"

    if prince_betrayed:
        "你曾假意结盟，然后在最关键的时刻将他出卖给王后。他被捕入狱时脸上的表情——不是愤怒，而是不可置信。"
        "但即便是背叛，也是精心计算的一步棋。他的倒下为你换来了王后的信任——那才是真正的筹码。"
    elif prince_ally:
        "他以为你是朋友。你确实对他不错——在他需要帮助时伸出手，在他迷茫时给出建议。"
        "他不知道的是，每一次「帮助」都经过精心计算，每一条「建议」都通向你需要的方向。"
    else:
        "你放出一条条真假掺半的消息，一步步将他逼入死角。退路被堵死，盟友被策反——最后他「自愿」退出了权力角逐。"
        "他以为是命运弄人。"

    "还有队长雷恩——棋盘上唯一一枚你从不当棋子用的棋子。"

    if rel_captain >= 60:
        "他隐约察觉过。有一次他在校场上问你：「大人，最近城里那些事……和您有关吗？」你说没有。他看了你很久，然后说「属下明白了」，再没问过第二次。"
        "他守他的城墙，练他的兵。你把艾登堡明面上的刀，完整地留给了他。"
    else:
        "你给他加了饷，扩了编。他管刀剑，你管暗处——两不相问。"
        "一个不问问题的武人，是阴影最好的邻居。"

    scene black with fade

    centered "{size=+8}影之王 · 尾声{/size}"
    centered "「在最深的黑暗中，你以为自己在操控一切。」"
    centered "「但也许——是黑暗在操控着你。」"

    pause 2.0

    return

## ============================================================
## 结局四：圣者守护 - 扩展尾声
## The Holy Guardian Epilogue
## ============================================================

label ending_faith_epilogue:

    scene black with fade

    centered "{size=+10}五年后{/size}"
    centered "{size=+6}王历二十七年·复活节{/size}"

    pause 1.0

    ## —— 第一幕：真理骑士团 ——

    scene bg church with dissolve

    "管风琴的旋律在教堂穹顶下回荡。"

    "阳光透过彩色玻璃窗洒下，在石板地面上投射出斑斓的光影。"
    "圣母像前，十二个年轻人单膝跪地，等待着神圣的时刻。"

    "你——真理骑士团的创立者，站在圣坛之前，手持受祝的长剑。"

    "五年前，你选择了信仰的道路。"
    "不是宗教的盲从，而是对善与正义的坚定信念。"

    "你创建了真理骑士团——一群誓死保护弱者、揭露腐败的骑士。"
    "他们不效忠于任何领主，只效忠于真理本身。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "你们即将宣誓成为真理骑士。这两个字不是挂在嘴上的——"

    player "是刻在骨头里的。从今天起，到你们合眼的那天。"

    player "你们将保护无力自保的人。你们将揭露被掩埋的真相。"

    player "你们将在黑暗中举起火把，即使那火光只够照亮一步的路。"

    player "你们准备好了吗？"

    $ hide_all_chars()
    "\"我们准备好了！\""

    "你举起长剑，依次触碰每个人的肩膀。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "以真理之名，以正义之名，以你们心中不灭的光——"

    player "起立吧，真理骑士。"

    "十二个年轻人站了起来。教堂里响起了庄严的颂歌。"

    hide player_char_img
    $ hide_all_chars("bishop_img")
    show bishop_img happy at left with dissolve

    "主教马修斯——已经八十多岁了。他坐在教堂角落的轮椅上，颤巍巍地鼓着掌。"

    bishop "好……好啊……"

    "典礼结束后，你走到老主教身边。"

    hide bishop_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "主教大人，感觉如何？"

    hide player_char_img
    $ hide_all_chars("bishop_img")
    show bishop_img at left with dissolve
    bishop "老了……眼花了……但今天这一幕，我看得清清楚楚。"

    bishop "你做到了我一辈子想做而做不到的事。"

    hide bishop_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "这也是您的功劳，主教大人。没有您的教导，就没有今天的骑士团。"

    hide player_char_img
    $ hide_all_chars("bishop_img")
    show bishop_img at left with dissolve
    bishop "不……功劳是你的。"

    "老主教握住你的手，力气已经很小了，但那份郑重让你动容。"

    bishop "这是我的赎罪。"

    hide bishop_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "赎罪？"

    hide player_char_img
    $ hide_all_chars("bishop_img")
    show bishop_img at left with dissolve
    bishop "当年你父亲遇害……我知道真相，却选择了沉默。"

    bishop "我害怕了。我以为沉默可以保全自己和教会。"

    bishop "但沉默是罪。比谎言更大的罪。"

    bishop "如今……看到这些年轻人立誓要打破沉默——"

    bishop "我终于觉得……上帝或许会原谅我了。"

    "他的声音颤抖着，浑浊的泪水顺着深深的皱纹流了下来。"

    hide bishop_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "上帝一定会的，主教大人。"

    hide bishop_img with dissolve

    ## —— 第二幕：父亲的大教堂 ——

    scene bg castle_exterior with dissolve

    "艾登堡的山坡上，一座宏伟的大教堂正在拔地而起。"

    "你给它起了一个名字——卡尔大教堂。"
    "以你父亲的名字命名。"

    "这不是一座普通的教堂。"
    "南方请来的石匠垒起高耸的尖塔，本地木匠做了温暖的木质内饰——这片土地上还没人这样盖过教堂。"
    "教堂的大门永远向所有人敞开——无论贫富贵贱，无论信仰深浅。"

    "今天，你亲自到工地监督施工。"

    "工人们在你身边忙碌着——搬石头、搅灰浆、安装彩色玻璃。"
    "有人在唱赞美诗。歌声在山谷中回荡，和着锤子敲击石头的节奏。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "东翼的穹顶还要再加固。冬天雪大，压塌了可不是闹着玩的。"

    $ hide_all_chars()
    "\"是，大人！\""

    "你蹲下身，检查一块基石的接缝。"

    "\"大人，您不用亲自动手的……\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "我父亲说过——「如果你不亲手触摸泥土，你就不会理解脚下的大地。」"

    if elena_romance:
        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve

        elena "泥巴都糊到脸上了，公爵大人。"

        "艾琳娜递过来一块手帕。她的表情带着一丝无奈，但嘴角是笑的。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "谢谢。你今天来得早。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "我来看看进度。顺便……想和你说些事。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "什么事？"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "你知道我不信上帝。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "我知道。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "但这五年来……看你做的这一切——"

        elena "骑士团、大教堂、孤儿院、流浪者收容所——"

        elena "我虽然不信上帝，但我信你。"

        elena "如果信仰能让一个人变成你这样——那也许信仰本身并不重要。"

        elena "重要的是……它让你成为了一个什么样的人。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "艾琳娜……"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "别感动了。走吧，今天还有三车石材等着验收呢。"

        "你笑了。"

        elena "对了。晚上别忘了回家吃饭。你已经连续三天在工地过夜了。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "好。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "你上次也这么说的。"

        hide elena_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "这次是真的。"

        hide player_char_img
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "……信你一次。"

        $ hide_all_chars()
        "她的笑容在阳光下很温暖。"

        hide elena_img with dissolve

    elif marriage_route:
        hide player_char_img
        $ hide_all_chars("ingrid_img")
        show ingrid_img at left with dissolve
        ingrid "泥巴糊了一脸。公爵大人亲自搬石头，传出去北边没人信。"

        hide ingrid_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你觉得这些钱花得不值。"

        hide player_char_img
        $ hide_all_chars("ingrid_img")
        show ingrid_img at left with dissolve
        ingrid "孤儿院、收容所——账上是亏的。但我在北边管过粮，我知道一件事：吃饱穿暖的人不会造反。"
        ingrid "你这不是行善，是把钱花在了刀刃前头。比养一支军队便宜。"

        hide ingrid_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "你总能把好事说得这么冷。"

        hide player_char_img
        $ hide_all_chars("ingrid_img")
        show ingrid_img at left with dissolve
        if marriage_warm:
            ingrid "冷归冷。可这五年，我也开始替那些孩子记名字了。"
            ingrid "别声张。传出去，北边更没人信。"
        else:
            ingrid "我只算账，不动感情。账是好账，我就支持。仅此而已。"

        $ hide_all_chars()
        "她替你擦掉脸上的泥，转身去验收石材了。渡鸦旗下的女儿，用她自己的方式，认下了你这条路。"

        hide ingrid_img with dissolve

    ## 赛琳(外章 · 南境)。艾琳娜/英格丽都是当场递手帕说俏皮话, 而赛琳不在场 ——
    ## 她的"出现"靠从南境寄来的东西; fall 线(玩家卖了她的港)用同一个位置的空缺: 什么都没寄。
    elif corsair_romance:
        hide player_char_img
        $ hide_all_chars()
        if southern_outcome == "fall":
            "你蹲在地基旁边抹灰浆。脸上糊了泥，没人讲。"

            "盐是从南边运来的——你签的那条路。拉盐的车夫不认识你，你也没搭话。"

            "没有什么南境来的木料。没有油纸条。"

            "你拿袖子蹭了一把脸。继续抹。"
        else:
            "你蹲在地基旁边，拿灰刀往石缝里抹浆。脸上大概也糊了一层——身边没人说你。"

            "工地外有人卸了两车木料。南境来的，没有发货单，没有收件人。搬运的人说船从潮汐港出发，在河港转的陆路。"

            "木料底下压着一张油纸条。字大得像写给瞎子看的，一行："

            "「柱子别用松木。」"

            "没有署名。不用署。"

            "你把纸条折了两折，塞进围裙口袋，跟那截绳结挤在一起。"

            "继续蹲着抹灰。脸上那层泥等会儿再说。"

    ## —— 第三幕：孤儿的提问 ——

    scene bg church with dissolve

    "傍晚。教堂的临时礼拜堂里，几个孤儿在蜡烛光下安静地读书。"

    "你创办的孤儿院就在教堂旁边。这些孩子——有的失去了父母，有的被遗弃。"
    "你给了他们一个家，一个名字，一个未来。"

    "一个七八岁的男孩走到你面前。他有一双很大很亮的眼睛。"

    "\"大人……我可以问你一个问题吗？\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "当然可以。"

    $ hide_all_chars()
    "男孩犹豫了一下，然后鼓起勇气——"

    "\"上帝真的存在吗？\""

    "教堂里安静了。其他孩子也抬起头，好奇地看着你。"

    "你看着孩子们仰起的脸。窗外的阳光正好照进教堂，把他们的头发染成金色。"

    menu:
        "\"是的。上帝存在，他一直在看着我们。\"":
            $ epilogue_faith_answer = "yes"

            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "是的。上帝存在。"

            player "你看不见他，摸不到他。但你能感受到他。"

            player "当你在黑暗中害怕时，心里那个告诉你「不要怕」的声音——那就是他。"

            player "当你看到别人受苦，心里那份不忍——那也是他。"

            player "他不在天上。他在你心里。在每一个善良的念头里。"

            $ hide_all_chars()
            "男孩想了想，点了点头。"

            "\"那……他为什么不帮我妈妈？妈妈生病的时候，我每天都祈祷。但她还是走了。\""

            "你蹲下身，和他平视。"

            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "我不知道。"

            player "但我知道——你的妈妈一定也在某个地方看着你。"

            player "就像上帝一样。看不见，但一直都在。"

            $ hide_all_chars()
            "男孩的眼睛红了。但他没有哭。他只是紧紧抱住了你。"

        "\"我不知道。但善良是真实的。\"":
            $ epilogue_faith_answer = "goodness"

            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "老实说……我不知道。"

            player "这个问题太大了，连最聪明的人都回答不了。"

            player "但有一件事我可以确定——善良是真实的。"

            player "你帮助别人时的快乐是真实的。你被别人帮助时的感动是真实的。"

            player "也许上帝就藏在这些真实的东西里面。也许不是。"

            player "但不管上帝存不存在——做一个善良的人，永远不会错。"

            $ hide_all_chars()
            "男孩歪着头想了一会儿。"

            "\"那……善良也会消失吗？就像我妈妈一样？\""

            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "不会。善良不会消失。"

            player "你妈妈对你的爱——那份善良——现在就在你心里。"

            player "只要你记得她，善良就会一直存在。"

            $ hide_all_chars()
            "男孩低下头，小声说了一句：「我会记得的。」"

        "\"答案在你自己心里。\"":
            $ epilogue_faith_answer = "heart"

            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "嗯，你胆子不小，敢问这个。"

            player "但这个问题的答案——不在我这里。"

            player "它在你心里。"

            player "你慢慢长大，会读很多书，见很多人，经历很多事。"

            player "总有一天你会想清楚——可能在某个失眠的夜里，也可能在你像我现在这么大的时候。"

            player "到时候——不管答案是什么——记得要对自己诚实。"

            $ hide_all_chars()
            "男孩眨了眨大眼睛。"

            "\"可是……如果我找到的答案和别人不一样呢？\""

            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "那也没什么。自己想明白的，比别人教的牢靠。"

            player "只有一条——想到什么就去想，别缩回去。"

            $ hide_all_chars()
            "男孩认真地点了点头。\"我记住了。\""

    "你摸了摸男孩的头。蜡烛的光芒柔和而温暖。"

    "窗外，夕阳正在西沉。"

    ## —— 第四幕：晚祷 ——

    scene bg church with dissolve

    "孩子们都回去睡了。教堂里只剩你一个人。"

    "你跪在圣坛前，双手合十。"

    "彩色玻璃窗在夕阳的余晖中绽放出最后一抹绚丽的光芒。"
    "红的、蓝的、金的——投射在你的身上、你的手上、你的脸上。"

    "你闭上眼，感受着光的温度。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "……"

    $ hide_all_chars()
    "你不知道该说什么。"
    "五年来你说过无数次祈祷词，但此刻——"
    "你只是静静地跪着。"

    "教堂外面传来了风声，像是远方的歌。"

    "你想起了父亲。想起了那些在黑暗中挣扎的日子。"
    "想起了背叛和阴谋。想起了鲜血和眼泪。"

    "然后——你想起了今天那个男孩的眼睛。"
    "大大的，亮亮的。充满了对世界最朴素的好奇。"

    "在那双眼睛里，没有恐惧，没有仇恨，没有阴谋。"
    "只有——一个简单的问题。"

    "你想了一会儿。然后把他刚才翻过的那本旧书又拿过来，在他可能看不懂但有图的章节，折了个角。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "在所有的结局中，这个最安静。"

    player "也许……这就够了。"

    $ hide_all_chars()
    "你站起身，走出了教堂。"

    "外面，暮色四合。第一颗星星出现在天际。"
    "空气中弥漫着山花的清香和远处农舍飘来的炊烟味道。"

    "你抬头看了一眼天。"

    "和平不是没有痛苦。但痛苦之后，日子还能往下过——这就够了。"

    "你慢慢走下台阶，朝着正在建造中的大教堂的方向走去。"

    "它还没有完工。脚手架还在，工人们的喊声从塔顶传下来。"

    "你站在工地外面看了一会儿。一个老石匠正在凿一块拱门用的石头，手里的凿子敲三下停一下，节奏稳定。"

    "再过五年，这座教堂可能还在建。老石匠可能等不到完工那天。"

    "但他今天还在凿。"


    ## ── 和平之后 ──

    "和平不是童话——每个人都得在新秩序里重新找到自己的位置。"

    "和平协议签署的那一天，王后在羊皮纸上按下了印章。"

    if queen_trust:
        "她保留了王后的头衔和宫殿，但交出了军权和任命权。她成为和平的象征——一座被修剪过的花园。"
        "你偶尔会在教堂遇见她。她的眼神复杂，但再没有了当年的冰冷。也许，她也在学着接受。"
    else:
        "她被迫签下了每一条款项。笔锋用力过重，羊皮纸差点被划破。"
        "她保留了头衔，但所有人都知道那只是空壳。她的不甘写在每一道皱纹里——但大势已去，再多的不甘也翻不起浪花。"

    "男爵在新秩序中找到了自己的位置——虽然未必是他想要的。"

    if baron_peace_path:
        "他成为了南部地区的自治代表。少了军权，多了责任。他偶尔抱怨文书工作太多，但你注意到他治下的税收从未拖欠。"
        "和平给了他另一种活法。他是否感激，你不知道。你只知道他不再是敌人了。"
    else:
        "他在改革条约上签了字，但所有人都看得出他心不甘情不愿。"
        "他在私下仍有怨言，偶尔在酒后念叨「旧日的好时光」。但怨言终究只是怨言。他没有力量翻盘，也没有勇气再赌一次。"

    "王子获得了他很久以来最稀缺的东西——第二次机会。"

    if prince_ally:
        "在教会的庇护下，他重新开始学习治国之道——不是宫廷里那套，而是走到人面前去听、去谈、去让步。"
        "他偶尔会写信给你，问一些关于信仰和责任的问题。那些信越来越成熟。你看到了变化的可能。"
    else:
        "他主动请求去西部边境领地。那里贫穷、偏远，但没有阴谋。"
        "他说他想赎罪。能不能做到是另一回事——至少他走出了王城。"

    "至于暗百合——"

    if dark_lily_joined:
        "你花了两年时间说服他们。最终，他们放下了面具和暗号，转型为一个公开的商业行会。"
        "有些老成员不愿意。但更多的人选择了走进阳光。地下的理想，终于有了地面的形状。"
    elif dark_lily_destroyed:
        "它已经不存在了。在你建立真理骑士团之前，它就已经消亡。如今没有人再提起那个名字。"
    else:
        "没有人去清剿它，但也没有人再需要它。在一个真相可以公开说出的世界里，暗影中的守护者失去了存在的意义。"
        "据说它在慢慢萎缩。不是被消灭，而是被和平本身吸收了。"

    "奥尔德里克在停战后的第二年递了辞呈。"

    if rel_aldric >= 50:
        "你没有批。你把他的职衔从管家改成了「顾问」——不用早起，不用站班，只在你拿不准的时候来喝一盏茶。"
        "他嘴上说这是变着法子留人，茶倒是一次没缺席过。"
    else:
        "这一次你批了。他回了城郊的老宅，照料他妻子留下的那小片葡萄园。"
        "每年新酒下窖，他都会让人给城堡送两桶。"

    "雷恩的军队在裁撤名单上——和平不需要那么多长矛。"

    "他没有抱怨。他把裁下来的老兵一个个安置好：会写字的去了商队，手稳的去了猎户行会，剩下的编进了巡防队。"

    "做完这些，他才来找你交还佩剑。你让他留着——「巡防队总得有人管。」他应了。"

    scene black with fade

    centered "{size=+8}圣者守护 · 尾声{/size}"
    centered "「在所有喧嚣的结局中，这是最安静的一个。」"
    centered "「没有铁骑，没有阴谋，没有王座。」"
    centered "「只有一座未完工的教堂，和一颗永远在追问的心。」"
    centered "「也许，这就够了。」"

    pause 2.0

    return

## ============================================================
## 结局五：民之守护者 - 扩展尾声
## The People's Lord Epilogue
## ============================================================

label ending_peoples_epilogue:

    scene black with fade

    centered "{size=+10}五年后{/size}"
    centered "{size=+6}王历二十七年·丰收节{/size}"

    pause 1.0

    ## —— 第一幕：丰收的喜悦 ——

    scene bg village with dissolve

    "最后一车麦子进仓时，赶车人拔下车辕上的草穗，插在了公示牌顶上。"

    "广场已经支起长桌。面包从烤炉里往外搬，苹果酒开了第一桶。谁家的活先做完，谁就先占到靠近提琴手的位置。"

    if wealth >= 60:
        "商队愿意在艾登堡过夜，集市沿着城墙多摆了一排摊位。领库也终于有余钱，能把桥和屋顶一处处补完。"
    else:
        "这里远称不上富庶。税收仍紧，歉收时仍得挨户核算口粮。集市能按期开门，田里的收成也足够把丰收节办起来。"

    if built_granary:
        "公仓门上挂着公开的收支牌。哪户领了几袋、仓里还剩多少，都写在上面；字被雨洇了，账房便重新描一遍。"
    else:
        "新公仓一直没能建成。各村只能把旧仓补了又补，分开存粮；遇到坏年景，谁先开仓仍会吵上一场。"

    "今天没人来催欠账。账房自己搬了条凳子坐在酒桶边，印章还挂在腰上。"

    "你换下礼服，端着木杯站在人群外。一个刚跳完舞的农妇把杯子塞给丈夫，朝你招手。"

    "\"领主大人，缺一个人。\""

    "你还没来得及推辞，已经被她拽进舞圈。"

    $ hide_all_chars("player_char_img")
    show player_char_img happy at left with dissolve
    player "慢一点。我只会前两步。"

    $ hide_all_chars()
    "\"那就别踩第三步！\""

    "她丈夫在圈外笑得最大声。你总算转完一圈，鞋跟沾满了打翻的酒。"

    if built_school:
        "学堂的孩子在长桌边替人写纸条。有人要写祝福，有人只想把欠自己的酒记清楚。"

        "一个女孩追上你，递来一张折得方方正正的纸。上面先写了你的名字，下面又挤着一行小字：『东村借了西村两把镰刀，收完麦子要还。』"

        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "字写得不错。账也记得明白。"

        $ hide_all_chars()
        "女孩把纸抢回去，说还少了借镰刀人的手印。她钻进人群找人去了。"

    if built_clinic:
        $ hide_all_chars()
        "诊所新馆也在今天开门。门前没有彩带，只有一张碍事的长凳和几个排队看病的人。"

        $ hide_all_chars("healer_img")
        show healer_img at left with dissolve
        healer "正好。把那张凳子往墙边挪挪，担架过不去。"

        hide healer_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "新馆开门第一天，你就让我搬凳子？"

        hide player_char_img
        $ hide_all_chars("healer_img")
        show healer_img at left with dissolve
        healer "不然呢？病人可不会因为领主站在门口就少疼一会儿。"

        hide healer_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "有道理。顺便替我看看膝盖，刚才跳舞扭了。"

        hide player_char_img
        $ hide_all_chars("healer_img")
        show healer_img at left with dissolve
        healer "能走过来，就先把凳子搬了。"

        hide healer_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "然后呢？"

        hide player_char_img
        $ hide_all_chars("healer_img")
        show healer_img happy at left with dissolve
        healer "然后去排队。"

        $ hide_all_chars()
        "你把长凳搬到墙边。门口的人往两旁让开，第一副担架被抬进新馆。"

    ## —— 第二幕：奥尔德里克的告别 ——

    scene bg palace_garden with dissolve

    "丰收节的喧嚣渐渐远去。"

    "你来到了城堡后面的花园。这里有一间小屋——你特意为奥尔德里克准备的。"

    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve

    $ hide_all_chars()
    "老管家坐在门前的摇椅上，膝盖上盖着一条毛毯。"
    "他的白发在秋风中轻轻飘动。面前放着一杯已经凉了的茶。"

    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "大人……您来了。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "丰收节不去凑热闹？"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "腿不行了。坐着听听热闹就够了。"

    "你在他身边坐下。花园里的菊花开得正艳。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "奥尔德里克，我做了一个决定。"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "嗯？"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "你从今天起退休。"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "退……退休？"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "你已经七十多岁了。够了。够了。"

    player "我给你准备了这间小屋。有花园，有菜地，有一棵苹果树。"

    player "你不用再操心任何事了。你可以种花，可以晒太阳，可以——"

    player "好好休息。"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img sad at left with dissolve
    aldric "大人……我……"

    "老管家的嘴唇颤抖着。他努力说些什么，但话到嘴边就碎成了零散的音节。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "你跟了我父亲三十年，又跟了我五年。三十五年了。"

    player "三十五年，你没有请过一天假。没有为自己做过一件事。"

    player "是时候了，奥尔德里克。你值得拥有自己的生活。"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "……三十六年。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "什么？"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img happy at left with dissolve
    aldric "是三十六年。不是三十年。"

    aldric "我四十岁那年进了卡尔大人的家门。到今年……三十六年了。"

    "他看着自己枯瘦的双手，嘴角慢慢浮起一个笑容。"

    aldric "三十六年了。"

    aldric "我终于可以种花了。"

    $ hide_all_chars()
    "他的声音很轻。但每一个字都像一颗种子，落在你心里。"

    "你没有说话。你只是把手搭在他的肩上。"

    "老管家再也忍不住，浑浊的泪水顺着满是皱纹的脸颊流了下来。"
    "他哭得像一个孩子——虽然他已经七十七岁了。"

    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "大人……谢谢您。"

    aldric "能在这里看着您长大……能看到艾登堡变成今天的样子……"

    aldric "老朽这辈子……值了。真的值了。"

    if aldric_will_fight:
        aldric "那天在城墙上——我说过要为您而战。您还记得吗？"
        hide aldric_img
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "我记得。你扛着剑站在弓手旁边，比谁都认真。"
        hide player_char_img
        $ hide_all_chars("aldric_img")
        show aldric_img at left with dissolve
        aldric "那是我这辈子做过最骄傲的事。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "值了。"

    $ hide_all_chars()
    "秋风卷起几片花瓣，落在老管家的膝盖上。"

    "他笑着拂去花瓣，像是在整理一件很珍贵的东西。"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "大人……有一件事我一直没说。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "嗯？"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "您的父亲……去世前的最后一句话是说给我听的。"

    aldric "他说——「照顾好我的孩子。他比我想象的更坚强。」"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "……"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "他说对了。您确实比他想象的更坚强。"

    aldric "不——比我们所有人想象的都更坚强。"

    "你转过脸去，不让老管家看到你红了的眼眶。"

    hide aldric_img
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "……去种你的花吧，老头子。"

    hide player_char_img
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "嗯。我会种很多。每一朵都用您和老领主的名字来命名。"

    $ hide_all_chars()
    "你站起身，拍了拍他的肩膀，然后转身离开。"

    "走了几步，你回头看了一眼——"

    "老管家已经站起来，颤巍巍地走向花园的角落。"
    "他弯下腰，开始翻土。"

    "阳光洒在他弯曲的背上。"
    "三十六年的忠诚，终于迎来了一个温柔的句号。"

    hide aldric_img with dissolve

    ## —— 第二幕半：留在身边的人 ——

    if elena_romance:
        $ hide_all_chars()
        scene bg village with dissolve
        "广场边的苹果木牌松了一颗钉子。艾琳娜踩着长凳扶住牌角，几个孩子在下面七嘴八舌地指挥。"
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "来得正好。扶住这边。"
        if rel_elena >= 50:
            hide elena_img
            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "领主在丰收节就做这个？"
            hide player_char_img
            $ hide_all_chars("elena_img")
            show elena_img at left with dissolve
            elena "那你扶稳些。刚才有个孩子差点让它砸到脚。"
            "她从长凳上跳下来，确认木牌不再摇晃，便牵住你的手。"
            elena "走。下一支曲子归我们。"
        else:
            elena "可以了。孩子们还缺一个领舞的人，您去吧。"
            "她替你拍掉肩头的木屑，又回身收拾锤子和钉子。你独自走向舞圈。"
        hide elena_img with dissolve
    elif marriage_route:
        $ hide_all_chars()
        scene bg castle_exterior with dissolve
        $ hide_all_chars("ingrid_img")
        show ingrid_img at left with dissolve
        "城堡门前，英格丽正在核对北境来客留下的礼单。门房接过她的披风，问晚饭照旧摆在哪里。婚后五年，她在这里有自己的房间、钥匙和随员，北疆的家书也直接送到城堡。"
        if marriage_warm:
            ingrid "外面还有最后一支舞。你若想学，我可以再教一次。"
            "散场后，她挽着你的手穿过城门。门厅里，两双沾了泥的鞋并排留在地毯外；谁也没急着叫人来收。"
        else:
            ingrid "北境的客人已经离城。礼单和回函都在书房，明早请您过目。"
            "回城时，你们一前一后穿过同一扇门。她走向自己的房间，厨房照惯例把晚饭摆在长桌两端。"
        hide ingrid_img with dissolve
    elif corsair_romance:
        $ hide_all_chars()
        scene bg village with dissolve
        $ hide_all_chars()
        "广场边，一队外乡乐师奏起潮汐港的旧曲。你在副歌里想起赛琳，却没有上前打听曲子的来处。"
        if southern_outcome == "fall":
            "第一段结束前，你放下没喝完的苹果酒，从侧巷回了城堡。"
            "门廊的灯还亮着。你让门房关上外门，自己上楼；那支曲子没有跟进来。"
        else:
            "你站在人群外把曲子听完。乐师漏掉换拍时，你用杯沿轻轻补了三下。"
            "最后一个音落下，你把空杯放进木盘，跟着散场的人群走回城堡。"
    else:
        $ hide_all_chars()
        scene bg castle_exterior with dissolve
        $ hide_all_chars()
        "丰收节散场后，门房一家仍围在炭盆边分最后一块节饼。值夜的书记抱着睡着的儿子来换班。"
        "他们见你经过便要起身。你摆手让他们继续，随后独自上楼；门厅里的笑声没有停。"

    ## —— 第三幕：治理之道 ——

    scene bg great_hall with dissolve

    "丰收节的第二天。一支来自南方克恩伯爵领的代表团抵达了艾登堡。"

    "领头的管事把几本税账放上桌。书脊换过，封面上还留着受潮后翘起的痕迹。"

    "\"领主大人，克恩伯爵派我们来向您请教治理之道。\""

    "\"田租越来越难收，商队也在绕路。伯爵让我们来问，艾登堡用了什么办法。\""

    if wealth >= 60:
        "\"这里也打过仗，如今商路却恢复了，领库还有钱修桥。\""
    else:
        "\"这里并不富裕，可村子没有继续空下去，税也还收得上来。\""

    "\"伯爵问，第一步该做什么。\""

    "你翻开最上面一本。每页都有应收总数，村名下面却大片空着。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "这本账上只有总数。你们平时就凭这个收租？"

    $ hide_all_chars()
    "管事把账本翻回前一页。"

    "\"各村该交多少，都在上面。\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "我问的不是该交多少。去年哪村欠收，哪段路被劫，哪个税吏多收过一遍——这里都没有。"

    $ hide_all_chars()
    "管事没有接话。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "先回去把这些空处补上。账补齐了，就把每村收了多少、花到哪里贴出去。错一笔，改一笔。"

    $ hide_all_chars()
    "\"若有人藏粮，或者借机赖账呢？\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "查到谁藏粮，就向谁追缴。别为了一个人的假账，把整村人的粮都搬走。"

    player "村子争水，就把地界、出工和用水时辰摆到同一张桌上。艾登堡为这些事吵到今天，也没找出一句话就能解决的办法。"

    $ hide_all_chars()
    "管事看了看几本账。"

    "\"伯爵要我带一个答案回去。\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "那就请他带着这些账去一趟收不上租的村子。看过以后，他自然知道该先改哪一笔。"

    $ hide_all_chars()
    "管事合上账本。"

    "\"多谢领主大人赐教。\""

    ## —— 第四幕：黄昏漫步 ——

    scene bg village with dissolve

    "第二天黄昏。代表团离开后，为期两天的丰收节也到了尾声。"

    "收摊的人把空木盘摞在路边。地上全是麦秆、果核和踩烂的彩带，明早还得有人来扫。"

    "\"[player_name]，晚上好！\""
    "\"[player_name]，尝尝今年的新酒！\""
    if built_school:
        "\"[player_name]，我家闺女会写名字了！她还替我看懂了收粮的账！\""
    else:
        "\"[player_name]，我家闺女跟修士认了字，刚会写自己的名字！\""

    "叫你名字的人多，叫头衔的人少。有人递酒，也有人隔着半条街提醒你，西边那段路还没修完。"

    "面包店正取出最后一炉面包。街对面的铁匠扶着儿子的手腕，教他把第一把锄头敲直。"

    if governance_education >= 20:
        "布告栏前围着几个人。一个半大孩子念新贴的收支，念到修桥的数目时，旁边立刻有人问为什么比上月多。账房被堵在中间，翻着底稿解释。"

    "街角坐着一个白发老妇，脚边放着一篮刚出炉的面包。你认得她。刚继承领地的那个冬天，她丈夫去世，家里连面包都没有；你曾在她桌上留下一袋银币。"

    "她也认出了你，从篮里拿起一块面包。"

    "\"用今年的新麦做的。您拿一块。\""

    "你接过面包。外壳还是温的，指尖沾了一点面粉。"

    "\"往年新麦先拿去抵租。今年交完，还剩了这一袋。\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "那你更该留着。"

    $ hide_all_chars()
    "\"家里还有。您快吃，凉了就硬了。\""

    "你咬了一口面包。"

    "是粗面，没放黄油。你吃完一半，把剩下的包进手帕。老妇坐回椅子上，低头数篮里还剩几块。"

    "天黑前，你带着半块面包回到城堡。大厅里已经摆好几张水渠图，账房在旁边等着。"


    ## —— 第五幕：晚年与远讯 ——

    "后来，广场上的账册换了一本又一本。你的头发白了，亲自出门丈量田界的次数也少了。"

    "一封王都来信送到书房时，封口已经裂开。随信抄来的提案上，挤着城镇行会、村社推举的代表，以及少数愿意公开账目的小领主的签名。"
    "纸上只有两项要求：公开地租与税款去向，让村社代表列席地方议事。"
    "第二封信只有半页：贵族席否决了提案。负责抄印、在市集请人按印的人被控『煽动抗税』；名单写到纸背，圈起的名字进了牢房。"
    "后来送来的不再是一份厚提案。城镇行会把提案拆成两份，一份只谈账，一份只谈列席。艾登堡的收支抄本仍附在后面，纸边被翻得起毛。"
    "有些领地先接受了公开账目，仓吏和包税人的亏空这才对得上。村社代表列席议事的提案仍被搁置。另一些来信说，领主撤下公示牌、赶走代表，地租收不上来时又把卫兵派进村子。"
    "你把每封信按日期压在艾登堡的账册下面。第二天，桌上仍是田界、欠税和没修完的路。"

    ## —— 第六幕：无字的石头 ——

    "你是在一个平凡的春日清晨走的。"
    "遗嘱没有安排仪仗，只让人在城堡那棵苹果树下埋一块无字的石头。"

    if built_school:
        "铁匠铺照常开了门，孩子们照常走进学堂。"
    else:
        "铁匠铺照常开了门，孩子们照常走进教堂侧屋去认字。"

    "各村仍按旧例推举自己的代表。午后，账房把新一页收支抄本贴到了广场的木板上。傍晚有人趁着丧期揭开抄本，抹去了其中几笔。账房当晚对过底稿，把被删的条目原样补回，重新钉好。"

    ## —— 第七幕：史册一角 ——

    "多年后，一名史家从王都议会的驳回卷宗里抽出这些信。封蜡碎了，纸边发黑；艾登堡账册和被捕者名单夹在最下面。"
    "一页页翻下去，提案改了又改。贵族席删去村社列席，城镇行会坚持保留公开账目；有的地方照办，有的地方把公示牌挂上几个月便撤下。"
    "艾登堡那一页最脏。后来的领主撤下公示牌，不再让村社代表进大厅。代表们带着旧账和旧章程守在大厅门外，雨水把纸边浸软了。几经争执，守门人让开了门，公示牌也重新挂回广场。"

    if queen_trust:
        "王后晚年退出议会，住进一座乡间庄园。她留下的卷宗里有一页暗百合的记录：艾登堡领主曾当面交底，页尾没有批注。"
    else:
        "王后拒绝了最初几轮让步。她的派系在争斗中瓦解，最终被迫离开王都；支持旧制度的人仍借她的名义发起过反扑。"

    if baron_peace_path:
        "男爵交出私人军队，后来成了地方议会代表。他熟悉旧贵族的账和人情，因此办成过不少事，也一直有人怀疑他只是换了位置保住权力。"
    else:
        "男爵组织过抵抗，战败后失去头衔和领地。他的旧部并未随之散尽，边地仍有冲突。"

    if prince_ally:
        "弗雷德里克化名去了南方教书。偶尔写些谈责任的文章，从不署王族旧姓。"
    else:
        "弗雷德里克流亡海外。复辟者用他的名字募钱、招兵；后来捐款渐少，边境骚乱却没有立刻停止。"

    if dark_lily_joined:
        "暗百合内部为公开身份和档案争了很久。一部分成员成为公开监察员；不愿公开的人可以离开，不再参与监察。地方议会则要求留下的人公开经费和案卷。"
    elif dark_lily_destroyed:
        "暗百合早已覆灭，只在残缺档案里留下几枚徽记和没有下文的名字。"
    else:
        "暗百合没有在一夜间消失。公开申诉和地方议会建立后，愿意留下的人越来越少，最后一批成员把徽章锁进箱底。"

    "雷恩把守军改成了小规模常备队与村社轮值并存。有人嫌村社轮值遇警时集结太慢，他只说，百姓需要的是能回家种地的兵，不是另一支只听一个人命令的私军。"
    "晚年时，他在校场旁开了一间磨农具的小铺。孩子们仍叫他队长。"

    scene black with fade

    centered "{size=+8}民之守护者 · 尾声{/size}"
    centered "艾登堡的收支账仍张贴在广场。"

    pause 2.0

    return

## ============================================================
## 隐藏结局：父与子
## The Father and Son Hidden Ending
## ============================================================

transform father_son_slow_push:
    xalign 0.5
    yalign 0.5
    zoom 1.0
    parallel:
        linear 20.0 zoom 1.025
    parallel:
        matrixcolor BrightnessMatrix(0.0)
        pause 1.8
        linear 0.18 matrixcolor BrightnessMatrix(0.018)
        linear 0.28 matrixcolor BrightnessMatrix(-0.008)
        linear 0.22 matrixcolor BrightnessMatrix(0.0)
        repeat

label ending_father_son_epilogue:

    $ play_music("audio/music/grief.ogg", fadein=2.0)

    scene black with fade

    centered "{size=+10}深夜{/size}"
    centered "{size=+6}一切结束之后{/size}"

    pause 1.5

    scene cg_father_son_empty as father_son_cg at father_son_slow_push with dissolve

    "深夜。"

    "所有人都睡了。城堡里安静得只能听到风穿过走廊的声音。"

    "你独自坐在父亲的书房里。"

    "这间书房——你已经不知道来过多少次了。"
    "每一次重大的选择之前，你都会来这里坐一坐。"
    "像是在寻找什么指引。"

    "今晚也一样。一切都结束了——阴谋、战争、真相。"
    "但有一件事还没有结束。"

    "你心里有一个声音一直在说——"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "还差一声告别。"

    $ hide_all_chars()
    "你看着父亲的书桌。墨水瓶旁有一只干枯的鹅毛笔，笔尖朝下搁着，像是主人刚放下一样。"

    "旁边一块镇纸，铜面磨得发亮。"
    "父亲去世以后，你一直没有动过这些东西。"

    "风从窗缝钻了进来。蜡烛火苗猛跳了一下。"

    "然后——"

    "你看到了。"

    $ play_sound("audio/sfx/heartbeat.ogg")
    show cg_father_son as father_son_cg with Dissolve(1.5)
    $ unlock_gallery("cg_father_son")

    "书桌对面的那把旧椅子上——坐着一个人。"

    "你的心跳漏了一拍。"

    "那个人穿着一件深蓝色的长袍，头发花白，面容清瘦。"
    "他看起来很疲倦，但眼神温和而明亮。"

    "是父亲。"

    "卡尔。"

    "他坐在他的旧椅子上，就像从前那样——一只手撑着头，微微侧着身子。"
    "你少年时常见他这样坐着，等你敲门。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "……父亲？"

    $ hide_all_chars()
    "\"你来了。\""

    "他的声音——和你记忆中一模一样。低沉、温和、带着一丝你小时候最熟悉的笑意。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "你……你是——"

    $ hide_all_chars()
    "\"坐下吧。\""

    "你不知道这是梦境，还是幻觉，还是别的什么。"
    "但你的脚不听使唤，走到了书桌前的椅子上，坐了下来。"

    "就这样——父与子，隔着一张书桌，面对面。"
    "像从前一样。"

    "\"让我看看你。\""

    "父亲仔细端详着你的脸。他的目光停留在你的眉眼之间、你的嘴角、你的双手。"

    "\"长大了。\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "……五年了。"

    $ hide_all_chars()
    "\"是啊。五年了。\""

    "他长长地叹了一口气，像是释然。"

    "\"你做到了我做不到的事。\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "什么？"

    $ hide_all_chars()
    "\"活下来。而且——不仅仅是活下来。\""

    "\"你找到了真相。你守护了这片土地。你没有被仇恨吞噬。\""

    "\"你比我强。\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "不。我只是……继承了你留下的东西。"

    player "你教给我的一切——全在这里。"

    player "如果不是你——"

    $ hide_all_chars()
    "\"嘘。\""

    "父亲微微摇头。他伸出手——"

    "但你知道那只手无法触碰你。"

    "他停在了半空中。然后，缓缓放下。"

    "\"我只有一个遗憾。\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "什么？"

    $ hide_all_chars()
    "\"没能看到你接过艾登堡。\""

    "\"没能在你第一次独自坐上领主席时，告诉你别慌。\""

    "\"也没能在今天拍着你的肩膀，说一句做得好。\""

    "\"这些……都是我亏欠你的。\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "你不亏欠我任何东西。"

    player "你用你的生命——你的死亡——教会了我什么是勇气。"

    player "你不在的每一天——我都在想你会怎么做。"

    player "你一直在我身边。从来没有离开过。"

    $ hide_all_chars()
    "父亲看着你。那双和你如此相似的眼睛里，有光在闪动。"

    "\"……是吗。\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "是。"

    $ hide_all_chars()
    "蜡烛在轻轻作响。烛泪沿着铜座缓缓流下。"

    "然后——父亲笑了。"

    "那是你记忆深处最温暖的笑容。"
    "不是英雄的笑。不是领主的笑。"
    "是一个父亲——看到自己的孩子平安长大后——最朴素的笑。"

    "\"我该走了。\""

    $ hide_all_chars("player_char_img")
    show player_char_img sad at left with dissolve
    player "父亲——"

    $ hide_all_chars()
    "\"别难过。我去的地方没有阴谋，没有战争，没有毒药。\""

    "\"只有安宁。\""

    "他站了起来。长袍的下摆似乎在溶解，边缘变得模糊而透明。"

    "\"照顾好自己。照顾好奥尔德里克——那个老顽固大概要把你烦死了。\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "……他很好。"

    $ hide_all_chars()
    "\"照顾好艾登堡。照顾好——你爱的人。\""

    "他的身影越来越淡。像是晨雾在阳光下慢慢消散。"

    show cg_father_son_empty as father_son_cg with Dissolve(2.0)

    "\"我的孩子。我为你骄傲。\""

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "父亲——等一下——"

    $ hide_all_chars()
    "你站起来，伸出手——"

    "但你的手穿过了空气。"

    "椅子是空的。"

    "书房里只有你一个人。"

    "蜡烛的火苗稳稳地燃烧着。风停了。"

    "一切都像什么都没有发生过。"

    "但你知道——有什么东西不一样了。"

    "父亲走了五年。直到现在，你才听见那句「我为你骄傲」。"

    "你在书桌前坐了很久。"

    "然后你站起来，走到门口。"

    "你回头最后看了一眼——"

    "父亲的椅子。父亲的书桌。父亲的墨水瓶。"

    "这些东西以后还会在这里。但你不需要再来寻找什么了。"

    "因为你找到了。"

    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "再见，父亲。"

    $ hide_all_chars()
    "你轻轻关上了书房的门。"

    "锁舌咔哒一声，落入了锁扣。"

    "走廊里很暗。但你的脚步——比任何时候都坚定。"

    "你朝自己的房间走去。"

    "明天还有很多事要做。还有很多路要走。"

    "但从今晚起——你不再是一个人了。"

    "因为你知道——无论你走多远——"

    "父亲的骄傲，会一直跟着你。"

    scene black with fade

    centered "{size=+8}隐藏结局：父与子{/size}"
    centered "「我的孩子。我为你骄傲。」"
    centered "「这句话，迟到了五年。」"
    centered "「关上那扇门——不是忘记。」"
    centered "「是终于学会了放手。」"

    pause 3.0

    return


label ending_side_characters_fate:

    ## 确定结局色调
    python:
        if ending_type in ("truth", "peoples_lord", "holy_guardian"):
            _fate_mood = "light"
        elif ending_type in ("iron_lord", "shadow_king"):
            _fate_mood = "neutral"
        else:
            _fate_mood = "dark"   ## borgia, vassal, fall

    ## ── 引子: 时间过去了 ──
    scene black with dissolve
    pause 1.0

    if _fate_mood == "light":
        play music "audio/music/dawn.ogg" fadein 3.0
    elif _fate_mood == "neutral":
        play music "audio/music/grief.ogg" fadein 3.0
    else:
        play music "audio/music/sad.ogg" fadein 3.0

    centered "{size=+4}— 回望战后旧事 —{/size}"

    pause 2.0

    ## ── 马库斯的归宿 ──
    if marcus_returned:
        ## 战前回归: 有具体下落
        if _fate_mood == "light":
            "战后第三个月, 你收到一封没有落款的信。"
            "信纸最上方画着外院后坡那棵歪脖子橡树——你和马库斯当年刻过名字的那一棵。"
            "信里只有一句话: 「冬日蜂巢解散了。我去南边走走。代我向那棵橡树问好。」"
            "你认得他的字。"
        elif _fate_mood == "neutral":
            "战后, 没有人再见过马库斯。"
            "雅各布·凡·霍恩的第三禁卫团反水那一仗里, 他在阵列最前方——后来人们清点战场, 没找到他的尸体, 也没找到他的剑。"
            "你愿意相信他还在某个你不知道的地方, 替别人发烧时把毯子让出去。"
        else:
            "马库斯没能活到最后。"
            "禁卫团反水那一仗成了你能撑到大殿前的唯一原因——但雅各布事后告诉你, 队伍最前面那个穿斗篷的, 他没认出来, 但战后清点伤亡, 那个位置的人没有名字。"
            "你猜得到那是谁。但你没说出来。"
    elif deep_marcus_truly_loyal:
        ## 未回归但忠诚: 悬念 + 哀
        if _fate_mood == "light":
            "你这一年里偶尔会去查王都的禁卫军名册, 没有找到马库斯的名字。"  # canon-ok: 结局尾声, 时间在终章之后, 跨一年合理
            "你愿意相信这是因为他混得比名册上的人更深。"
            "你愿意相信而已。"
        elif _fate_mood == "neutral":
            "马库斯的下落, 你这一年没有打听到任何确切的消息。"  # canon-ok: 结局尾声, 时间在终章之后, 跨一年合理
            "礼拜堂的教士寄来一封信, 说有个叫马库斯的昔日侍从托人捐了一笔不大不小的善款, 没有留地址。"
            "你把信收在了书桌最底层的抽屉里。"
        else:
            "你这一年里只听到过一次马库斯的名字——是从一个押解犯人的官差嘴里, 顺口提了一句。"  # canon-ok: 结局尾声, 时间在终章之后, 跨一年合理
            "你没敢追问下去。"
    else:
        ## 没建立忠诚: 淡淡的怀旧
        if _fate_mood == "light":
            "当年一起当侍从的同伴里, 偶尔有人来信。"
            "马库斯不在那些来信的人当中。"
            "但你记得他——尤其是某个春日, 他靠在门框上咬苹果的样子。"
        elif _fate_mood == "neutral":
            "当年一起当侍从的那些朋友, 这两年里散得各处都是。"
            "马库斯成了你想不起最后一面是哪一年的人。"
        else:
            "当年一起当侍从的同伴几乎都没有再联络。"
            "你偶尔会想, 当年那个叫马库斯的朋友——大概也已经把你忘了。"

    pause 1.5

    ## ── 卡尔的归宿 ──
    if karl_returned:
        ## 深度回归: 完成温特菲尔德线
        if _fate_mood == "light":
            "至于卡尔——"
            "你确实抽空去过一次温特菲尔德村。"
            "他父亲坟前那棵橡树, 已经长得遮天蔽日。"
            "卡尔自己的坟在橡树旁边, 没有立大碑, 只有一块小小的石头, 上面刻着: '温特菲尔德的最后一个商人——他还清了所有的账。'"
            "村里的人说, 他是去年冬天走的。走得很安静。"
        elif _fate_mood == "neutral":
            "卡尔回北方之后, 没有再听到他的消息。"
            "你托人打听过一次, 得到的回答是: 温特菲尔德的橡树下多了一座新坟, 守墓人说那是一个'走南闯北一辈子, 最后才回家的人'。"
            "你没有去亲眼看。你怕去了, 反而对不起他想要的安静。"
        else:
            "卡尔留下的那个木匣, 救了你的命, 也让你走到了今天。"
            "但他自己, 没能等到这一天。"
            "他离开艾登堡的第三个月, 北方下了一场大雪。雪停后, 温特菲尔德村的守墓人在橡树下发现了一具冻僵的身体。"
            "他没有等冬天过去。"
    elif karl_returned_letter_only:
        ## 浅版: 收到一封信, 没再有消息
        if _fate_mood == "light":
            "卡尔留下的那封信, 你保留到了今天。"
            "信里说让你将来去看一眼温特菲尔德的那棵橡树——你这两年没有去。"
            "但你知道, 总有一天你会去。"
        elif _fate_mood == "neutral":
            "卡尔的那封信是他最后留下的东西。"
            "你后来打听过, 温特菲尔德的橡树下确实多了一座坟, 是不是他的, 已经没人能说得清。"
        else:
            "卡尔的信你还留着。"
            "信里的那枚金币, 你用红绳串了起来, 挂在书房的窗钩上。"
            "风吹过的时候, 偶尔会响一下。"
    elif karl_past_done:
        ## 深度认识但未在 ch4-ch5 回归: 怀念 + 悬念
        if _fate_mood == "light":
            "卡尔在你战前的某一天悄悄离开了艾登堡, 没有告别。"
            "你早知道他姓温特菲尔德——那枚他攥了二十年的铜徽章。"
            "你打听过那个家族——已经被王后家族灭了二十年。你猜他回去把家族墓园修了。"
        elif _fate_mood == "neutral":
            "卡尔在你回艾登堡之前就走了。"
            "他跟你说过他真正的姓氏——温特菲尔德。"
            "你希望他能在北方找到他想找的东西。但没有再听到他的消息。"
        else:
            "卡尔在战争开始前就消失了。"
            "你大概知道他回了北方, 那个被王后家族灭门的村子。"
            "你希望他至少能在父亲坟前喝一壶酒。"
            "至于之后——你不愿意去想。"
    elif karl_met:
        ## 浅认识: 淡淡的提及
        if _fate_mood == "light":
            "集市上偶尔还有人提起一个'行走四方的商人卡尔'。"
            "你不确定是不是同一个人。"
        elif _fate_mood == "neutral":
            "市集上那个叫卡尔的商人, 这两年没再来过艾登堡。"
            "他大概有他自己的路要走。"
        else:
            "你想起来还见过一个叫卡尔的商人。"
            "但已经记不清最后一次是什么时候。"
    ## else: 完全不认识卡尔的玩家, 跳过

    pause 1.5

    ## ── 叔公的下落 (第三章 · 铁刺派支线) ──
    ## 只给走过备用支线的玩家 (fate 为空 = 赴约线/加入线/老档, 整段静默跳过)。
    ## 双轴: ch3_cult_leader_fate(4) × _fate_mood(3)。命名铁律: captured/replaced
    ## 可用"艾德蒙", arrested/negotiated 只能"叔公/首领"(那两条线没报过名)。
    if ch3_cult_leader_fate == "captured":
        if _fate_mood == "light":
            "新法庭收走了艾德蒙。你签了移交文书，没有多写一个字。"

            "听证的日子你没有去王都。有人问起，你说领地走不开。那天你在书房坐了一整个下午。"
        elif _fate_mood == "neutral":
            "艾德蒙还关在艾登堡。地牢里有人按时送饭、换稻草、点灯。"

            "你偶尔走下去坐一会儿。他偶尔说两句话。大多数时候你们只是各自沉默。"
        else:
            "有人说城堡地牢深处还关着一个人。新仆从不敢问，旧仆从不敢答。"

            "你上一次走下去是什么时候？锁没生锈——看守还在轮班。这就够了。"

        pause 1.5
    elif ch3_cult_leader_fate == "arrested":
        if _fate_mood == "light":
            "王都传来消息：铁刺派首领的案子已列入新法庭第三批审理名单。"

            "你没有写信催，也没有替他求情。你在父亲的画像前站了一会儿，然后去批下一份公文。"
        elif _fate_mood == "neutral":
            "铁刺派首领的案子一直没排上。王都有更要紧的事。你也有。"

            "偶尔想起来的时候，通常是因为翻到了父亲的旧物。然后你合上抽屉，接着办公。"
        else:
            "你的叔公还关在王都。你没有问过，王都也没有通知你。"

            "书房里那幅全家画像被你翻了过去，面朝墙。不是因为恨——是因为画里每个人的眼睛都和你一样。"

        pause 1.5
    elif ch3_cult_leader_fate == "negotiated":
        if _fate_mood == "light":
            "温和派彻底回归正统之后，你的叔公就从所有消息里消失了。"

            "有人说在南方的修道院见过一个满脸疤痕的男人。你没有派人去查。"
        elif _fate_mood == "neutral":
            "你的叔公再没有出现过。温和派的人不提他，你也不问。"

            "铁刺派旧据点变成了仓库和马厩。你路过的时候没多看过一眼。"
        else:
            "有传言说你的叔公还活着。也有传言说他死在了路上。两种你都听过。"

            "你把那些传言和所有关于铁刺派的旧事一起，压在案头那摞永远批不完的文书底下。"

        pause 1.5
    elif ch3_cult_leader_fate == "replaced":
        if _fate_mood == "light":
            "新政颁布后第一个月，你下令解散了所有据点。中间人烧掉联络暗号，骨干各领一笔遣散费，走得干干净净。"

            "艾德蒙被移交新法庭。地牢空了之后，你让人在里面存了酒。"
        elif _fate_mood == "neutral":
            "那张网还在。你已经习惯了每周翻阅三份没有署名的密报。"

            "艾德蒙偶尔隔着铁栏问你外面的消息。你偶尔回答。这是你们之间最接近寻常的东西。"
        else:
            "你已经说不清铁刺派还剩多少人了。中间人链条越来越长，末端的人连你的代号都不知道。"

            "艾德蒙在地牢里笑过一次。你没有问他笑什么。你怕他说「你果然和我一样」。"

        pause 1.5

    ## ── 赛琳的归宿 (外章 · 南境) ──
    ## 只给定过情的玩家 —— 他为她拒掉了艾琳娜, 这里得有个交代。
    ## **她的下落是双轴的**: 既看主线结局色调(_fate_mood), 也看他在南边干了什么
    ## (southern_outcome) —— 卖了她港的人和替她保住港的人, 不该收到同一个后来。
    if corsair_romance:
        if southern_outcome == "fall":
            if _fate_mood == "light":
                "有人说在远洋见过一条船。旧船身，新涂装。航线绕开了所有你签过字的港口。每一个。"
                "你不确定是不是她。你希望是。"
            elif _fate_mood == "neutral":
                "渡鸦号没再回过潮汐港。新货主把旧码头拆了一半，建了仓库。"
                "没人知道赛琳去了哪。没人问你。你也不会去问。"
            else:
                "渡鸦号失踪了。不是沉——没有残骸，没有浮木。就是再也没出现。"
                "潮汐港现在叫别的名字。盐路还在跑，利润不错。你签的那份特许状锁在书房第二个抽屉。"
                "有时候你打开那个抽屉。看一眼。关上。"

        elif southern_outcome == "free":
            if _fate_mood == "light":
                "渡鸦号上个月被人在东海岸认出来了。据说她收了一批走不了公会航线的小船主，领着人家跑新路。"
                "你没收到信。也没指望。她走的时候说过——不欠谁，不等谁。"
            elif _fate_mood == "neutral":
                "有南境来的商人提过渡鸦号。说那条船还在跑，旗还挂着。"
                "别的不清楚。她没捎过话，你也没托人问。"
            else:
                "很久没人提过渡鸦号了。潮汐港那边的人说她出过一次远洋，回来以后把联盟的牌子摘了。"
                "没有谁知道她去了哪里。你有时候站在城墙上看南边。不为什么。"

        else:
            ## ruler / vassal / outwit —— 港还在, 但换了个说了算的
            if _fate_mood == "light":
                "南境偶尔有消息来。渡鸦号还在跑，她收了几个年轻船主当徒弟。"
                "她没捎过话给你。你从商人嘴里拼出来的。这样也行。"
            elif _fate_mood == "neutral":
                "有商人从南边来，提过渡鸦号。说还在，旗还挂着。"
                "别的不知道。她没捎过话。你也没托人问。"
            else:
                "渡鸦号还在。但南境来的人说她跑船的次数越来越少，有时候船在港里一停就是半个月。"
                "你知道那不像她。你什么都没做。"

        pause 1.5

    ## ── 收尾 ──
    if _fate_mood == "light":
        centered "{size=+4}陪你走到这里的那些人, 名字你都还记得。{/size}"
    elif _fate_mood == "neutral":
        centered "{size=+4}你走到了这里。该记着的人, 你都记着。{/size}"
    else:
        centered "{size=+4}你走到了这里。身后空出来的位置, 你数得清。{/size}"

    pause 3.0

    return
