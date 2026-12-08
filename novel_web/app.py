# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 23:26:06 2026

@author: PC-WIN11
"""

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

CATEGORIES = ["愛情", "奇幻", "校園", "懸疑", "科幻", "遊戲"]

NOVELS = [
    {
        "id": 1,
        "title": "星光下的魔法學院",
        "author": "林語晨",
        "genres": ["奇幻", "校園"],
        "popularity": 3,
        "summary": "新生在浮空學院學習元素魔法，同時揭開校徽背後的古老秘密。"
    },
    {
        "id": 2,
        "title": "雨季結束前的告白",
        "author": "周子瑜",
        "genres": ["愛情", "校園"],
        "popularity": 3,
        "summary": "從社團搭檔到彼此心意相通，一段在畢業季前悄然萌芽的青春故事。"
    },
    {
        "id": 3,
        "title": "第十二號時間迴廊",
        "author": "陳柏翰",
        "genres": ["懸疑", "科幻"],
        "popularity": 2,
        "summary": "太空站研究員發現每天凌晨三點都會重來，必須在倒數前找出真相。"
    },
    {
        "id": 4,
        "title": "月光酒館與旅人",
        "author": "蘇婉婷",
        "genres": ["奇幻", "愛情"],
        "popularity": 3,
        "summary": "只在滿月現身的酒館裡，調酒師與跨越時空的旅人相遇。"
    },
    {
        "id": 5,
        "title": "霧社舊校舍的鐘聲",
        "author": "張家豪",
        "genres": ["懸疑", "校園"],
        "popularity": 2,
        "summary": "校刊社成員為調查傳說中的午夜鐘聲，意外拼湊出三十年前的往事。"
    },
    {
        "id": 6,
        "title": "零重力戀人",
        "author": "許雅雯",
        "genres": ["科幻", "愛情"],
        "popularity": 2,
        "summary": "在軌道殖民地工作的兩位工程師，在危機任務中重新認識彼此。"
    },
    {
        "id": 7,
        "title": "灰燼王座的繼承者",
        "author": "吳宗霖",
        "genres": ["奇幻"],
        "popularity": 3,
        "summary": "流亡王子重返王國，在權謀與龍族契約之間尋找自己的道路。"
    },
    {
        "id": 8,
        "title": "不在場證明的咖啡香",
        "author": "蔡佩君",
        "genres": ["懸疑"],
        "popularity": 2,
        "summary": "一間街角咖啡館連續發生竊案，推理迷店員從杯測細節找出破綻。"
    },
    {
        "id": 9,
        "title": "光年之外的回聲",
        "author": "鄭宇軒",
        "genres": ["科幻"],
        "popularity": 3,
        "summary": "深空探測船收到來自未知星系的訊號，船員面臨改寫人類歷史的抉擇。"
    },
    {
        "id": 10,
        "title": "操場盡頭的琴房",
        "author": "黃思妤",
        "genres": ["校園", "愛情"],
        "popularity": 2,
        "summary": "為了保住老舊琴房，音樂班與美術班學生攜手籌辦校園音樂祭。"
    },
    # --- 以下為附件 文本.pdf 匯入之 30 本小說 ---
    {
        "id": 11,
        "title": "鹹魚魔女的二周目生存法則",
        "author": "巴比倫偵探",
        "genres": ["奇幻"],
        "popularity": 3,
        "summary": "繼承遊戲滿級存檔卻遭閨蜜背刺隕落，三周目重生成見習魔女，立志用遊戲 BUG 與穿模技巧當條快樂鹹魚。"
    },
    {
        "id": 12,
        "title": "百鍊飛升錄",
        "author": "虛眞",
        "genres": ["奇幻"],
        "popularity": 3,
        "summary": "山村少年秦鳳鳴誤食無名朱果踏入修真路，以煉器與製符天賦闖蕩修仙界。"
    },
    {
        "id": 13,
        "title": "艾澤拉斯:從擲骰子開始成神",
        "author": "隻烏啊",
        "genres": ["奇幻", "遊戲"],
        "popularity": 2,
        "summary": "艾倫穿越艾澤拉斯卻綁定 DND 擲骰系統，憑藉離譜檢定結果在奇幻世界一路鬧出神級名場面。"
    },
    {
        "id": 14,
        "title": "讓你當荒涼領主,你竟反手弑神?",
        "author": "陳嘉華",
        "genres": ["奇幻"],
        "popularity": 3,
        "summary": "異界貴族遭流放至極兇絕地德克撒斯領，靠血脈功法、神丹與魔獸軍團逆襲崛起，反手挑戰神明。"
    },
    {
        "id": 15,
        "title": "讓你替身,你成九天第一尊?",
        "author": "布一二",
        "genres": ["奇幻"],
        "popularity": 2,
        "summary": "小村莊少年周凡被迫充當九仙宗大師兄的替身，卻在風波中一步步登臨九天之巔。"
    },
    {
        "id": 16,
        "title": "凡人修仙:從廢丹房雜役開始",
        "author": "木色鋼筆",
        "genres": ["奇幻"],
        "popularity": 3,
        "summary": "青雲門廢丹房雜役顧雙成意外獲得能進化丹藥與萬物的小樹苗，從下品靈根逐步邁向強者巔峰。"
    },
    {
        "id": 17,
        "title": "凡人魔修,黑市撿到落魄師姐",
        "author": "夢境重鑄",
        "genres": ["奇幻"],
        "popularity": 2,
        "summary": "正道弟子趙毅被坑害成魔宗臥底，手握神女錄並在黑市收留落魄師姐，開啟修煉與傳承之路。"
    },
    {
        "id": 18,
        "title": "聚寶仙途",
        "author": "鮮衣怒馬",
        "genres": ["奇幻"],
        "popularity": 2,
        "summary": "五靈根少年王塵在青玄宗從武奴起步，憑藉能變廢為寶的藥罐兒逆天改命，追尋仙道。"
    },
    {
        "id": 19,
        "title": "大道仙爐",
        "author": "林冰炎",
        "genres": ["奇幻"],
        "popularity": 2,
        "summary": "蒼雲宗雜役李元意外得到可將廢丹化為極品丹藥的神秘小黑罐，在宗門夾縫中修法煉丹求生。"
    },
    {
        "id": 20,
        "title": "全民洪荒,我獲得冥河傳承",
        "author": "南畔遇知秋",
        "genres": ["奇幻"],
        "popularity": 3,
        "summary": "全民覺醒血脈的洪荒時代，測出未入級的林墨秋開啟冥河老祖傳承，在危機中鎮守國門。"
    },
    {
        "id": 21,
        "title": "開局被借運?我可是小天師啊!",
        "author": "半碗清補涼",
        "genres": ["奇幻"],
        "popularity": 2,
        "summary": "融合靈異、娛樂圈與商圈元素的都市修道故事，主角面對借運算計以天師本事化解危機。"
    },
    {
        "id": 22,
        "title": "逆流 1983",
        "author": "北川",
        "genres": ["科幻"],
        "popularity": 3,
        "summary": "重生回到 1983 年，沒有金手指與系統，靠著打漁經驗與時代眼光從小舢板起步打造船隊。"
    },
    {
        "id": 23,
        "title": "嫡姐慘死?她擡棺殺瘋京城!",
        "author": "青黛",
        "genres": ["奇幻"],
        "popularity": 2,
        "summary": "北雁皇城風雲再起，宋南枝身著紅衣騎裝直奔皇城，為家族與真相展開凌厲復仇。"
    },
    {
        "id": 24,
        "title": "列車求生,我能升華一切",
        "author": "聽孔雀",
        "genres": ["科幻", "遊戲"],
        "popularity": 2,
        "summary": "在求生列車挑戰中獨自前行，憑藉升華進化的能力在險境中步步領先。"
    },
    {
        "id": 25,
        "title": "重生72:三槍轟出萬元戶!",
        "author": "天地無憾",
        "genres": ["科幻"],
        "popularity": 2,
        "summary": "重生回到 1972 年，陳超面對算計與困境果斷反擊，在年代浪潮中獵財改命。"
    },
    {
        "id": 26,
        "title": "我一個紈絝,執掌江山很合理吧?",
        "author": "打得你喵喵叫",
        "genres": ["奇幻"],
        "popularity": 3,
        "summary": "方馳穿越成國公府敗家子，開局便面臨科舉舞弊與還債危機，只能靠謀略與武力逆轉乾坤。"
    },
    {
        "id": 27,
        "title": "我不做妾",
        "author": "不知綠",
        "genres": ["愛情"],
        "popularity": 2,
        "summary": "穿越女何盈嘉在封建世子蕭曜身邊步步為營，不甘淪為附庸，決心掙脫命運枷鎖。"
    },
    {
        "id": 28,
        "title": "穿成心機女,秀才夫君要休妻",
        "author": "熊賢",
        "genres": ["愛情"],
        "popularity": 2,
        "summary": "末世穿越者伍子珊成了古代秀才李譽的妻子，憑藉空間與異能種田求生，卻讓夫君改口不肯放手。"
    },
    {
        "id": 29,
        "title": "四十九條末世規則",
        "author": "小草昂揚",
        "genres": ["懸疑", "科幻"],
        "popularity": 2,
        "summary": "末世規則降臨天水星，違規者將面臨致命懲罰，穿越者關瞳意外看見規則背後的隱藏規則。"
    },
    {
        "id": 30,
        "title": "被逼入贅,我種田崛起橫掃天下",
        "author": "古明月夜",
        "genres": ["奇幻"],
        "popularity": 3,
        "summary": "為質十餘年的林楓歸家後遭逼入贅，轉而發展實業與軍工，一步步站上權力頂峰。"
    },
    {
        "id": 31,
        "title": "阿娘掌家,全家逆襲",
        "author": "糖油粑粑真好吃",
        "genres": ["科幻"],
        "popularity": 2,
        "summary": "穿越局王牌任務者穿成農村寡婦李柒柒，強勢整頓家務與刁難，帶領全家改寫命運。"
    },
    {
        "id": 32,
        "title": "穿成亂世寡嫂,靠空間南遷搞基建",
        "author": "顧婉音",
        "genres": ["科幻"],
        "popularity": 2,
        "summary": "帶著物資房屋穿越的時錦原本只想躺平，卻在亂世饑荒中帶領家人南遷求生並扛起族群重擔。"
    },
    {
        "id": 33,
        "title": "凌霄花上",
        "author": "西子情",
        "genres": ["愛情"],
        "popularity": 3,
        "summary": "寒夜逃亡的虞花淩因半壇酒與神祕公子結緣，一路殺入京城並捲入朝堂與宮廷漩渦。"
    },
    {
        "id": 34,
        "title": "寧抱香枝",
        "author": "白和光",
        "genres": ["愛情"],
        "popularity": 2,
        "summary": "體格清瘦的王三牛生於大力士之家，殺豬種地皆不擅長，最終靠科舉一路走進朝堂。"
    },
    {
        "id": 35,
        "title": "拈花問鼎",
        "author": "鳳輕",
        "genres": ["愛情"],
        "popularity": 2,
        "summary": "失蹤十一年的英國公嫡女謝梧重返京城，與信王秦牧及府中眾人展開一場波譎雲詭的皇庭博弈。"
    },
    {
        "id": 36,
        "title": "全職劍修",
        "author": "清酒半壺",
        "genres": ["遊戲", "奇幻"],
        "popularity": 3,
        "summary": "《八荒》第一法修林霽塵遭背叛隕落後重生回開服前一天，改練劍修搶占先機，迎接遊戲融入現實。"
    },
    {
        "id": 37,
        "title": "NBA:開局獲得庫裡三分技能包",
        "author": "王飛鴻",
        "genres": ["遊戲"],
        "popularity": 2,
        "summary": "王楓夢回 2003 年開局獲得三分技能包，在籃球賽場一路挑戰傳奇球星、登頂籃壇。"
    },
    {
        "id": 38,
        "title": "足球:國足開除,獎勵遠射必進卡",
        "author": "足球:不正不",
        "genres": ["遊戲"],
        "popularity": 2,
        "summary": "葉辰穿越 2011 年踏上綠茵場，遭國家隊開除後覺醒系統，憑藉遠射實力在歐洲賽場打出名堂。"
    },
    {
        "id": 39,
        "title": "女扮男裝打電競:平等打爆眾生",
        "author": "陳歲歲歲歲歲",
        "genres": ["遊戲"],
        "popularity": 3,
        "summary": "網吧代打高手陳昭陽女扮男裝踏入電競圈，與隊友一路拼搏向冠軍賽發起挑戰。"
    },
    {
        "id": 40,
        "title": "什麼叫悟道型射手啊",
        "author": "這很科學阿",
        "genres": ["遊戲"],
        "popularity": 2,
        "summary": "老將許哲重生回青訓時期再戰《英雄聯盟》電競舞台，在重走職業路上迎來技術與心態突破。"
    },
]

NOVEL_MAP = {n["id"]: n for n in NOVELS}


def calculate_score(novel: dict, selected_genres: set, favorites: list, ratings: dict) -> dict:
    novel_genres = set(novel["genres"])

    selected_score = len(novel_genres & selected_genres) * 3

    fav_overlap = 0
    for fav_id in favorites:
        fav_novel = NOVEL_MAP.get(int(fav_id))
        if fav_novel:
            fav_overlap += len(novel_genres & set(fav_novel["genres"]))
    fav_score = fav_overlap * 2

    rating_overlap = 0
    for nid_str, score in ratings.items():
        if int(score) >= 4:
            rated_novel = NOVEL_MAP.get(int(nid_str))
            if rated_novel:
                rating_overlap += len(novel_genres & set(rated_novel["genres"]))
    rating_score = rating_overlap * 2

    popularity_score = novel["popularity"]

    total = selected_score + fav_score + rating_score + popularity_score
    return {
        "total": total,
        "selected_score": selected_score,
        "fav_score": fav_score,
        "rating_score": rating_score,
        "popularity_score": popularity_score,
    }


@app.route("/")
def index():
    return render_template("index.html", categories=CATEGORIES)


@app.route("/api/recommend", methods=["POST"])
def recommend():
    payload = request.get_json(silent=True) or {}
    selected_genres = set(payload.get("selected_genres", []))
    favorites = payload.get("favorites", [])
    ratings = payload.get("ratings", {})
    keyword = (payload.get("keyword") or "").strip().lower()

    results = []
    for novel in NOVELS:
        if keyword:
            match_title = keyword in novel["title"].lower()
            match_author = keyword in novel["author"].lower()
            match_genre = any(keyword in g.lower() for g in novel["genres"])
            if not (match_title or match_author or match_genre):
                continue

        score_info = calculate_score(novel, selected_genres, favorites, ratings)
        results.append({**novel, "score": score_info})

    results.sort(key=lambda x: (x["score"]["total"], x["popularity"], -x["id"]), reverse=True)
    return jsonify({"novels": results})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)