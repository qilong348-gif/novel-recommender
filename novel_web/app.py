from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# 原始小說資料（包含初始 40 本與擴充的 100 本，共 140 本）
RAW_NOVELS = [
    {"title": "星光下的魔法學院", "author": "林語晨", "genres": ["奇幻", "校園"], "popularity": 3, "summary": "新生在浮空學院學習元素魔法，同時揭開校徽背後的古老秘密。"},
    {"title": "雨季結束前的告白", "author": "周子瑜", "genres": ["愛情", "校園"], "popularity": 3, "summary": "從社團搭檔到彼此心意相通，一段在畢業季前悄然萌芽的青春故事。"},
    {"title": "夜班地鐵的第 13 站", "author": "陳柏翰", "genres": ["懸疑"], "popularity": 2, "summary": "凌晨一點準時發車的神秘列車，只有看得到月台倒數的人才能上車。"},
    {"title": "月光酒館與旅人", "author": "蘇婉婷", "genres": ["奇幻", "愛情"], "popularity": 3, "summary": "只在滿月現身的酒館裡，調酒師與跨越時空的旅人相遇。"},
    {"title": "數據深淵的守門人", "author": "張家豪", "genres": ["科幻", "懸疑"], "popularity": 2, "summary": "資安工程師在城市核心網路中發現會自我演化的異常程式碼。"},
    {"title": "全職代練的逆襲之路", "author": "黃冠宇", "genres": ["遊戲"], "popularity": 2, "summary": "被戰隊淘汰的替補選手轉戰地下代練，用冷門角色打出一片天。"},
    {"title": "灰燼王座的繼承者", "author": "吳宗霖", "genres": ["奇幻"], "popularity": 3, "summary": "流亡王子重返王國，在權謀與龍族契約之間尋找自己的道路。"},
    {"title": "青春籃球社的最後一球", "author": "許佳穎", "genres": ["校園"], "popularity": 2, "summary": "面臨解散危機的校隊在全國大賽前夕迎來轉學生控球後衛。"},
    {"title": "光年之外的回聲", "author": "鄭宇軒", "genres": ["科幻"], "popularity": 3, "summary": "深空探測船收到來自未知星系的訊號，船員面臨改寫人類歷史的抉擇。"},
    {"title": "午夜兇案推理社", "author": "蔡依伶", "genres": ["懸疑", "校園"], "popularity": 2, "summary": "大學推理社社員在舊校舍調查一樁塵封二十年的失蹤事件。"},
    {"title": "鹹魚魔女的二周目生存法則", "author": "巴比倫偵探", "genres": ["奇幻"], "popularity": 3, "summary": "繼承遊戲滿級存檔卻遭閨蜜背刺隕落，三周目重生成見習魔女，立志用遊戲 BUG 與穿模技巧當條快樂鹹魚。"},
    {"title": "戀愛腦魔王與他的社畜勇者", "author": "白夜行者", "genres": ["奇幻", "愛情"], "popularity": 2, "summary": "為了讓勇者多看自己一眼，魔王天天在邊境放水送裝，卻把過勞勇者逼成了黑化抖 S。"},
    {"title": "賽博算命師的都市傳說", "author": "霓虹貓", "genres": ["科幻", "懸疑"], "popularity": 2, "summary": "在義體橫行的霓虹都市裡，用演算法與塔羅牌幫人算命的街頭駭客，意外捲入企業政變。"},
    {"title": "把校園霸凌者寫進恐怖遊戲", "author": "紙紮人", "genres": ["懸疑", "校園", "遊戲"], "popularity": 2, "summary": "擅長作畫的轉學生把現實中的惡霸做成 VR 驚悚關卡，遊戲裡的規則正一步步變成現實。"},
    {"title": "星艦甜點師的宇宙食譜", "author": "奶油星球", "genres": ["科幻"], "popularity": 2, "summary": "在廢棄太空站開餐館的甜點師，用合成食材做出讓星際海盜集體投降的草莓大福。"},
    {"title": "青梅竹馬每天都在裝失憶", "author": "糖醋排骨", "genres": ["愛情", "校園"], "popularity": 2, "summary": "昨晚才剛告白成功的竹馬隔天醒來卻說什麼都不記得，一場高甜又抓馬的試探拉鋸戰就此展開。"},
    {"title": "我在副本裡當 NPC 躺贏", "author": "摸魚王", "genres": ["遊戲", "奇幻"], "popularity": 2, "summary": "穿進高難度生存遊戲成為新手村賣水 NPC，靠著賣水與偷聽玩家情報默默存下全服首富身家。"},
    {"title": "霧港燈塔下的雙重人格", "author": "海鹽焦糖", "genres": ["懸疑"], "popularity": 2, "summary": "暴風雨夜受困孤島燈塔的六名房客中，有一人正在照著舊報紙上的連環命案名單逐一執行。"},
    {"title": "機甲維修工的星辰婚約", "author": "鋼鐵玫瑰", "genres": ["科幻", "愛情"], "popularity": 2, "summary": "底層機甲技師意外修好了帝國王牌機甲，卻發現機甲核心裡住著傲嬌又毒舌的皇室繼承人。"},
    {"title": "社團招新那天我召喚出神明", "author": "橘子汽水", "genres": ["奇幻", "校園"], "popularity": 2, "summary": "為了湊滿五個人不被廢社，民俗研究社在社辦畫陣招魂，結果真的把一位愛喝珍奶的山神請了出來。"},
    {"title": "深海潛航員的最後廣播", "author": "深藍鯨", "genres": ["科幻", "懸疑"], "popularity": 2, "summary": "在馬里亞納海溝萬米深處失聯的潛水器，每隔二十四小時就會傳回一段來自未來的求救音檔。"},
    {"title": "反派千金只想準時下班", "author": "珍珠奶茶", "genres": ["奇幻"], "popularity": 2, "summary": "穿成小說裡註定領便當的惡役大小姐，她決定不搶男主、不害女主，每天準點關燈睡覺保命要緊。"},
    {"title": "電競大神的假戲真做日常", "author": "鍵盤俠客", "genres": ["遊戲", "愛情"], "popularity": 2, "summary": "為了應付催婚與緋聞，高冷打野選手找來同戰隊女分析師協議交往，結果假戲越演越真。"},
    {"title": "舊書店裡的時光寄信人", "author": "秋風書籤", "genres": ["愛情"], "popularity": 2, "summary": "巷弄盡頭的老書店有一只舊郵筒，投進去的信會寄給過去或未來的自己，也牽起兩顆孤獨的心。"},
    {"title": "零重力競技場的王牌射手", "author": "星塵子彈", "genres": ["科幻", "遊戲"], "popularity": 2, "summary": "在無重力太空站舉行的全息射擊聯賽中，盲眼狙擊手靠聽聲辨位與空間感創下零失誤傳說。"},
    {"title": "怪談廣播電台的午夜來電", "author": "黑貓夜話", "genres": ["懸疑"], "popularity": 2, "summary": "每晚十二點準時開播的靈異電台，某天接通了一通來自三年前已經過世聽眾的電話。"},
    {"title": "馴龍師的佛系養龍手冊", "author": "小火龍", "genres": ["奇幻"], "popularity": 2, "summary": "別人的龍噴火毀城，他的噴火龍只會幫忙烤地瓜、暖被窩，順便在魔王軍面前打瞌睡。"},
    {"title": "畢業旅行前的秘密交換日記", "author": "夏末微風", "genres": ["愛情", "校園"], "popularity": 2, "summary": "高三畢旅前夕，一本遺落在圖書館的交換日記讓原本互看不順眼的班長與體育股長有了交集。"},
    {"title": "仿生人管家不會夢見電子羊", "author": "銀翼齒輪", "genres": ["科幻"], "popularity": 2, "summary": "陪伴獨居老作家二十年的家用仿生人，在主人離世後決定踏上旅程，替他完成最後一部小說。"},
    {"title": "密室逃脫設計師的完美犯罪", "author": "拼圖大師", "genres": ["懸疑"], "popularity": 2, "summary": "號稱能設計出無人能解機關的密室大師，在自己的開幕派對上設下了一場沒有出口的生死遊戲。"},
    {"title": "卡牌召喚師的歐皇養成記", "author": "錦鯉附體", "genres": ["遊戲", "奇幻"], "popularity": 2, "summary": "抽卡永遠保底的非洲人意外獲得隱藏 SSR 券，從此在卡牌對戰賽場上一路順風順水。"},
    {"title": "暴雨夜的便利商店奇遇", "author": "關東煮", "genres": ["愛情"], "popularity": 2, "summary": "颱風夜值大夜班的工讀生，遇見全身淋濕卻拿著一把古董雨傘前來買熱飲的神秘女孩。"},
    {"title": "時間迴圈裡的第 99 次考試", "author": "鬧鐘響了", "genres": ["懸疑", "校園"], "popularity": 2, "summary": "只要期末考不及格就會回到考前第一天，為了擺脫無限輪迴，學渣被迫展開地獄式特訓。"},
    {"title": "星際拓荒者的綠洲計畫", "author": "綠芽星球", "genres": ["科幻"], "popularity": 2, "summary": "在荒蕪沙漠星球上種出第一朵花的植物學家，用微光生態圈讓死寂的星球重新有了呼吸。"},
    {"title": "靈異攝影師的陰陽眼底片", "author": "暗房顯影", "genres": ["懸疑", "奇幻"], "popularity": 2, "summary": "用傳統底片相機拍攝街景的攝影師，沖洗出來的照片裡總會多出肉眼看不見的委託人身影。"},
    {"title": "美食系勇者的魔物料理教室", "author": "椒鹽龍蝦", "genres": ["奇幻", "遊戲"], "popularity": 2, "summary": "不打怪練級反而專研史萊姆果凍與鳳凰蛋料理，勇者小隊靠著美食收服了整座迷宮。"},
    {"title": "天台星空的悄悄話", "author": "銀河系", "genres": ["愛情", "校園"], "popularity": 2, "summary": "晚自習結束後總在頂樓看星星的兩個人，在望遠鏡的另一端分享著不敢對別人說的煩惱。"},
    {"title": "量子駭客的記憶銀行", "author": "光纖舞者", "genres": ["科幻", "懸疑"], "popularity": 2, "summary": "在記憶可以被買賣與加密的未來世界，一名記憶修復師發現自己最珍貴的童年片段被人竄改了。"},
    {"title": "貓咪咖啡館的占卜師", "author": "肉球占卜", "genres": ["奇幻", "愛情"], "popularity": 2, "summary": "店裡每隻貓都通靈的療癒咖啡館，幫迷惘的都市男女牵起紅線，也悄悄治癒了占卜師的心。"},
    {"title": "末日避難所的最後一盞燈", "author": "餘燼微光", "genres": ["科幻", "懸疑"], "popularity": 2, "summary": "永夜降臨後的地下城中，負責維持照明的技師發現能源核心正在被某種未知生物啃食。"},
]

EXTRA_NOVEL_TITLES = [
    "星穹之下的咒文圖書館", "夏日祭典的煙火與約定", "第 7 號觀測站的幽靈訊號", "勇者公會的薪水小偷", "雪國列車的最後一張車票",
    "校園怪談社的午夜試膽", "機甲戰姬的星海遠征", "玻璃花房裡的未寄情書", "鏡中世界的替身契約", "全息網遊之神級鍛造師",
    "深空航道上的走私商船", "銀髮魔女的甜點委託", "圖書館地下室的失蹤案", "籃球場邊的橘色夕陽", "量子風暴下的倖存者",
    "吸血鬼伯爵的早起困難症", "音遊少女的節奏奇蹟", "古宅鐘樓的十三聲敲響", "星際快遞員的危險包裹", "櫻花樹下的轉學生秘密",
    "亡靈法師的日常養生學", "末日廢土的二手軍火商", "雨聲白噪音裡的戀愛頻率", "雙生偵探的完美不在場證明", "龍族學院的菜鳥馴龍官",
    "虛擬偶像的幕後操盤手", "極光營地的流星許願瓶", "時間管理局的實習特務", "廢棄遊樂園的捉迷藏", "星門開啟前的最後倒數",
    "貓耳女僕的魔法咖啡廳", "電競替補的決賽奇蹟", "迷霧森林的提燈人", "單車社少年的海岸線", "AI 畫家的自我意識覺醒",
    "詛咒人偶的深夜來訪", "精靈族的現代創業指南", "海風吹過的第一封情書", "太空電梯的恐怖劫持", "地下格鬥場的隱形冠軍",
    "黃昏天橋的偶然重逢", "星雲鯨魚的遷徙之路", "占星師的錯誤預言", "卡牌大師的逆轉一擊", "舊公寓的 404 號房",
    "星際礦工的意外寶藏", "史萊姆的魔王養成計畫", "畢業典禮後的操場約定", "記憶刪除中心的逃亡者", "黑魔法商店的禁忌商品",
    "重力失控的太空站", "校園廣播站的秘密情歌", "深淵獵人的討伐手冊", "戰棋大師的殘局破解", "雪夜便利店的溫暖重逢",
    "基因改造人的自由之戰", "占卜塔羅的命運輪盤", "星光祭典的雙人舞會", "時空裂縫的旅人筆記", "馴獸師的奇幻動物園",
    "賽博偵探的電子義眼", "夏日海邊的沙灘排球", "古堡管家與吸血鬼少爺", "攻略副本的一百種方法", "星際艦隊的菜鳥艦長",
    "晚自習後的教室奇遇", "暗影刺客的休假日常", "平行宇宙的另一個我", "魔法掃帚的飛行大賽", "城市傳說的都市獵人",
    "月色下的鋼琴二重奏", "星核能源的爭奪戰", "鬼屋探險隊的直播事故", "RPG 世界的路人甲逆襲", "冬日溫泉的意外邂逅",
    "機械公爵的少女心", "星際賞金獵人的搭檔", "校慶舞台的奇蹟一曲", "犯罪側寫師的最後拼圖", "光明聖女的摸魚日記",
    "光速航行者的孤獨旅程", "秘密基地的青春約定", "迷宮守護者的日常煩惱", "電競俱樂部的菜鳥教練", "星塵花海的浪漫告白",
    "幽靈船長的寶藏地圖", "未來學園的 AI 班導師", "元素使的冒險小隊", "午夜計程車的奇怪乘客", "太空殖民地的第一聲啼哭",
    "甜品師的魔法烤箱", "偵探事務所的貓店長", "星際戰場的醫療兵", "夏日冰品的戀愛酸甜", "封印解除的遠古巨龍",
    "網路謠言的真相調查", "虛擬世界的真實心跳", "星河盡頭的燈塔守望者", "社團聯展的青春火花", "異界商人的跨界貿易",
]

EXTRA_AUTHORS = [
    "林子晴", "陳冠宇", "張雅婷", "王柏鈞", "李佩珊", "劉宇辰", "蔡欣妤", "楊子軒", "許雅雯", "鄭博仁",
    "謝宛臻", "郭俊宏", "洪詩涵", "曾宥嘉", "邱姿穎", "廖家豪", "賴怡君", "周承翰", "徐郁婷", "孫瑋哲",
]

EXTRA_SUMMARIES = [
    "在充滿未知變數的日常與冒險之間，主角一步步揭開隱藏在表象之下的真相。",
    "當命運的齒輪開始轉動，看似平凡的選擇卻悄然改變了所有人的未來軌跡。",
    "結合策略、默契與臨場反應的精彩交鋒，每一次抉擇都考驗著角色的信念。",
    "在笑淚交織的成長旅程中，陪伴與理解成為穿越風雨最堅定的力量。",
    "跨越規則與極限的挑戰正式展開，隱藏在背後的秘密正等待被一一拼湊。",
]

GENRE_KEYWORDS = {
    "愛情": ["告白", "戀愛", "情書", "情歌", "婚約", "重逢", "浪漫", "雙人舞", "甜品", "冰品", "悄悄話", "寄信人"],
    "奇幻": ["魔法", "魔女", "魔王", "勇者", "龍", "精靈", "咒文", "占卜", "塔羅", "聖女", "史萊姆", "異界", "封印", "幽靈", "吸血鬼", "馴龍", "馴獸"],
    "校園": ["學院", "校園", "社團", "轉學生", "畢業", "晚自習", "校慶", "籃球", "單車", "天台", "教室", "班導師"],
    "懸疑": ["夜班", "推理", "兇案", "失蹤", "怪談", "密室", "暗房", "鐘樓", "偵探", "側寫", "謠言", "詛咒", "404", "幽靈船"],
    "科幻": ["數據", "光年", "賽博", "星艦", "星際", "太空", "機甲", "仿生人", "量子", "AI", "光速", "末日", "基因", "重力", "星核", "星雲"],
    "遊戲": ["全職", "代練", "副本", "NPC", "電競", "卡牌", "音遊", "全息", "網遊", "戰棋", "RPG", "鍛造", "射擊"],
}


def infer_genres_from_title(title: str, existing_genres=None) -> list[str]:
    genres = list(existing_genres) if existing_genres else []
    for genre, keywords in GENRE_KEYWORDS.items():
        if genre not in genres and any(kw in title for kw in keywords):
            genres.append(genre)
    if not genres:
        genres.append("奇幻")
    return genres


def build_novels(max_count: int = 140) -> list[dict]:
    combined = []

    for item in RAW_NOVELS:
        combined.append({
            "title": item["title"],
            "author": item["author"],
            "genres": infer_genres_from_title(item["title"], item.get("genres")),
            "popularity": item["popularity"],
            "summary": item["summary"],
        })

    for idx, title in enumerate(EXTRA_NOVEL_TITLES):
        if len(combined) >= max_count:
            break
        author = EXTRA_AUTHORS[idx % len(EXTRA_AUTHORS)]
        summary_base = EXTRA_SUMMARIES[idx % len(EXTRA_SUMMARIES)]
        popularity = 3 if idx % 5 == 0 else (2 if idx % 2 == 0 else 1)
        combined.append({
            "title": title,
            "author": author,
            "genres": infer_genres_from_title(title),
            "popularity": popularity,
            "summary": f"《{title}》由{author}創作。{summary_base}",
        })

    trimmed = combined[:max_count]

    # 先依 popularity 由高到低排序（Python 的 sort 為穩定排序，人氣相同時保留原本順序）
    ranked_by_popularity = sorted(
        trimmed,
        key=lambda n: (-n["popularity"], n["title"]),
    )

    # 排序完成後再依序給予 #1, #2, #3... 編號，讓初始編號與原始人氣榜一致
    novels = []
    for idx, item in enumerate(ranked_by_popularity, start=1):
        novels.append({
            "id": idx,
            "title": item["title"],
            "author": item["author"],
            "genres": item["genres"],
            "popularity": item["popularity"],
            "summary": item["summary"],
        })

    return novels


NOVELS = build_novels(max_count=140)
ALL_GENRES = ["愛情", "奇幻", "校園", "懸疑", "科幻", "遊戲"]


@app.route("/")
def index():
    return render_template("index.html", genres=ALL_GENRES, total_count=len(NOVELS))


@app.route("/api/recommend", methods=["POST"])
def recommend():
    data = request.get_json(silent=True) or {}
    keyword = (data.get("keyword") or "").strip().lower()
    selected_genres = data.get("genres") or []
    preferred_genres = data.get("preferred_genres") or []
    favorites = set(data.get("favorites") or [])
    ratings = data.get("ratings") or {}
    clicks_map = data.get("clicks") or {}

    results = []
    for novel in NOVELS:
        nid = novel["id"]
        nid_str = str(nid)
        title_lower = novel["title"].lower()
        author_lower = novel["author"].lower()
        genres = novel["genres"]

        if keyword:
            matched_kw = (
                keyword in title_lower
                or keyword in author_lower
                or any(keyword in g.lower() for g in genres)
            )
            if not matched_kw:
                continue

        genre_overlap = len(set(selected_genres) & set(genres))
        if selected_genres and genre_overlap == 0:
            continue

        pref_overlap = len(set(preferred_genres) & set(genres))
        pref_genre_score = pref_overlap * 2

        filter_score = genre_overlap * 3
        fav_score = 4 if (nid in favorites or nid_str in favorites) else 0

        raw_rating = ratings.get(nid_str, ratings.get(nid, 0))
        try:
            rating_val = int(raw_rating)
        except (TypeError, ValueError):
            rating_val = 0
        rating_score = max(0, min(5, rating_val)) * 2

        raw_clicks = clicks_map.get(nid_str, clicks_map.get(nid, 0))
        try:
            click_count = max(0, int(raw_clicks))
        except (TypeError, ValueError):
            click_count = 0
        click_score = min(click_count, 10)

        pop_score = novel["popularity"]
        total_score = filter_score + fav_score + rating_score + pref_genre_score + click_score + pop_score

        results.append({
            **novel,
            "score": total_score,
            "click_count": click_count,
            "score_breakdown": {
                "filter": filter_score,
                "favorite": fav_score,
                "rating": rating_score,
                "preferred_genre": pref_genre_score,
                "click": click_score,
                "popularity": pop_score,
            },
        })

    # 依推薦總分由高到低排序；總分相同時依人氣度與原始編號排序
    results.sort(key=lambda x: (-x["score"], -x["popularity"], x["id"]))

    return jsonify({
        "total": len(results),
        "novels": results,
    })


if __name__ == "__main__":
    app.run(debug=True)
