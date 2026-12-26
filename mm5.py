# -*- coding: utf-8 -*-
"""v6.0 可切换五模式图标记忆图（参照 whole-bible-study mm.css 与 three-forms-of-unity/hct.html）。
五个模式：
  1. 一屏图块 (grid)   — 紧凑精细图块，手机一屏看全，核心主题完整不截断
  2. 完整标题 (full)   — 完整标题 + 记忆关键词
  3. 结构分组 (bands)  — 按教义群组分带着色
  4. 救赎脉络 (thread) — 纵向流动叙事线
  5. 速记自测 (quiz)   — 点击翻开记忆口诀，再点直达正文
"""
import html as H
from c_titles import BC37, BC_GROUPS, HC52, PART_COL, PART_RANGE, DORT_SUB
import t87

MODES = [
    ("grid", "① 一屏图块"),
    ("full", "② 完整标题"),
    ("bands", "③ 结构分组"),
    ("thread", "④ 救赎脉络"),
    ("quiz", "⑤ 速记自测"),
]

def _render_mm(mm_id, title, badge, items, bands, grid_cls=""):
    """items: list of dicts {id, num, short, title, key, emo, col, band}
       bands: list of dicts {id, title, sub, col, desc}"""
    tabs = "".join(
        f'<button type="button" class="mm-tab{" on" if i == 0 else ""}" data-mm-mode="{m}" aria-pressed="{"true" if i == 0 else "false"}">{lbl}</button>'
        for i, (m, lbl) in enumerate(MODES)
    )
    # Mode 1: compact one-screen tile grid (full untruncated short/core topic)
    m1 = f'<div class="mm-p mm-g {grid_cls}" data-mm-p="grid">' + "".join(
        f'<a class="mt" href="#{it["id"]}" style="--c:{it["col"]}" title="{H.escape(it["num"] + " " + it["title"] + "：" + it["key"])}">'
        f'<i>{it["emo"]}</i><b>{H.escape(it["num"])}</b><span>{H.escape(it["short"])}</span></a>'
        for it in items
    ) + '</div>'

    # Mode 2: full titles + mnemonic keywords
    m2 = '<div class="mm-p mm-g mm-full" data-mm-p="full" hidden>' + "".join(
        f'<a class="mt" href="#{it["id"]}" style="--c:{it["col"]}">'
        f'<i>{it["emo"]}</i><b>{H.escape(it["num"])}</b><span><strong>{H.escape(it["title"])}</strong><small>{H.escape(it["key"])}</small></span></a>'
        for it in items
    ) + '</div>'

    # Mode 3: structure bands
    by_b = {}
    for it in items:
        by_b.setdefault(it["band"], []).append(it)
    m3_parts = []
    for b in bands:
        bitems = by_b.get(b["id"], [])
        tiles = "".join(
            f'<a class="mt" href="#{it["id"]}" style="--c:{it["col"]}"><i>{it["emo"]}</i><b>{H.escape(it["num"])}</b><span>{H.escape(it["short"])}</span></a>'
            for it in bitems
        )
        m3_parts.append(
            f'<div class="mm-band" style="--c:{b["col"]}">'
            f'<h5>{H.escape(b["title"])}<small>{H.escape(b["sub"])}</small></h5>'
            f'<div class="mm-g mm-bg">{tiles}</div></div>'
        )
    m3 = '<div class="mm-p mm-bands" data-mm-p="bands" hidden>' + "".join(m3_parts) + '</div>'

    # Mode 4: redemptive story thread
    m4_parts = []
    for idx, b in enumerate(bands, 1):
        bitems = by_b.get(b["id"], [])
        chips = "".join(
            f'<a class="mm-ch" href="#{it["id"]}" style="--c:{it["col"]}">{it["emo"]} <b>{H.escape(it["num"])}</b> {H.escape(it["short"])}</a>'
            for it in bitems
        )
        m4_parts.append(
            f'<li class="mm-st" style="--c:{b["col"]}">'
            f'<span class="mm-sn">{idx}</span>'
            f'<div class="mm-sb"><h5>{H.escape(b["title"])}<small>{H.escape(b["sub"])}</small></h5>'
            f'<p>{H.escape(b["desc"])}</p><div class="mm-chs">{chips}</div></div></li>'
        )
    m4 = '<ol class="mm-p mm-thread" data-mm-p="thread" hidden>' + "".join(m4_parts) + '</ol>'

    # Mode 5: self-test flip/reveal cards
    m5 = (
        '<div class="mm-p mm-quiz" data-mm-p="quiz" hidden>'
        '<div class="mm-qbar"><span>点击卡片翻看记忆口诀；点「直达」跳到对应条文。</span>'
        '<button type="button" class="mm-qall" data-mm-qall>全部显示/隐藏口诀</button></div>'
        '<div class="mm-g mm-qg">' + "".join(
            f'<div class="mk" style="--c:{it["col"]}" tabindex="0" role="button" aria-expanded="false">'
            f'<div class="mk-h"><i>{it["emo"]}</i><b>{H.escape(it["num"])}</b><span>{H.escape(it["title"])}</span></div>'
            f'<div class="mk-a"><small>{H.escape(it["key"])}</small><a class="mk-go" href="#{it["id"]}">直达 →</a></div></div>'
            for it in items
        ) + '</div></div>'
    )

    return (
        f'<section class="mm-wrap reveal" id="{mm_id}" aria-label="{H.escape(title)}">'
        f'<h3 class="mmh"><span class="mmi">🗺️</span><span>{H.escape(title)}</span><span class="mmc">{H.escape(badge)}</span></h3>'
        f'<div class="mm" data-mm="{mm_id}">'
        f'<div class="mm-tabs" role="tablist" aria-label="记忆图显示模式">{tabs}</div>'
        f'{m1}{m2}{m3}{m4}{m5}'
        f'</div></section>'
    )

def bc_mm5():
    g_by_n = {}
    for gid, gname, gcol, lo, hi, _ in BC_GROUPS:
        for n in range(lo, hi + 1):
            g_by_n[n] = (gid, gcol)
    items = []
    for n in range(1, 38):
        title, kw, _ = BC37[n]
        gid, col = g_by_n[n]
        items.append({
            "id": f"bx-{n}",
            "num": f"{n}",
            "short": title,
            "title": f"第{n}条 {title}",
            "key": kw,
            "emo": t87.BC.get(n, "📜"),
            "col": col,
            "band": gid,
        })
    desc_map = {
        "g1": "先认识神是谁（第1条），再确立如何认识神：受造界与圣经正典的充分权威（第2–7条）。",
        "g2": "独一真神三个位格，承接古代三大普世信经，基督与圣灵皆为真神（第8–11条）。",
        "g3": "神创造并护理万有，人按神形像被造却堕落陷于原罪与全然败坏（第12–15条）。",
        "g4": "从永恒拣选、应许、道成肉身与代赎，到因信称义、成圣善行与唯一中保（第16–26条）。",
        "g5": "基督历代保守真教会，赐下三记号、圣职治理与合乎圣经的秩序纪律（第27–32条）。",
        "g6": "神赐洗礼与圣餐两个圣礼作恩约可见的记号与印记，坚固软弱的信心（第33–35条）。",
        "g7": "在今世按圣经顺服政府秩序，在逼迫中仰望基督再来作公义与安慰的审判官（第36–37条）。",
    }
    bands = [
        {"id": gid, "title": f"{gname}", "sub": f"第{lo}–{hi}条（{hi-lo+1}条）", "col": gcol, "desc": desc_map[gid]}
        for gid, gname, gcol, lo, hi, _ in BC_GROUPS
    ]
    return _render_mm("mm-bc37", "比利时信条 37 条 · 五模式图标记忆图", "37 条 · 7 群 · 一屏总览", items, bands, "mm-bc37")

def hc_mm5():
    items = []
    for n in range(1, 53):
        title, part, kw, _ = HC52[n]
        col = PART_COL[part]
        items.append({
            "id": f"ld{n}",
            "num": f"{n}",
            "short": title,
            "title": f"主日{n} {title}",
            "key": kw,
            "emo": t87.HC.get(n, "🕯️"),
            "col": col,
            "band": part,
        })
    desc_map = {
        "总纲": "主日1以「生与死唯一的安慰」统摄全书：认识困苦、拯救与感恩。",
        "困苦": "主日2–4从神的律法认识人的罪与愁苦，显明人无力自救。",
        "拯救": "主日5–31借中保基督、使徒信经十二条与洗礼圣餐，宣告白白的拯救。",
        "感恩": "主日32–52以十诫与主祷文指引蒙恩儿女一生敬拜、顺服与祷告的感恩生活。",
    }
    bands = [
        {"id": p, "title": lbl, "sub": f"主日{lo}–{hi}（{hi-lo+1}主日）", "col": PART_COL[p], "desc": desc_map[p]}
        for p, lbl, lo, hi in PART_RANGE
    ]
    return _render_mm("mm-hc52", "海德堡要理问答 52 主日 · 五模式图标记忆图", "52 主日 · 129 问 · 一屏总览", items, bands, "mm-hc52")

def dort_mm5():
    heads = [
        ("section1", "第一项 · 神的拣选与弃绝", "U 无条件拣选", "#5aa9e6", "救恩的源头在创世以前神主权的恩典，不是预见人的信心。"),
        ("section2", "第二项 · 基督的受死与救赎", "L 确定的救赎", "#d4af37", "基督之死价值无限，神定意并有效拯救一切所赐给子的人。"),
        ("section3-4", "第三、四项 · 败坏与归信", "T+I 全然败坏与有效恩召", "#e07a5f", "堕落的人全然无能自救，圣灵借福音大能重生并更新人的意志。"),
        ("section5", "第五项 · 圣徒的坚忍", "P 圣徒蒙保守", "#81b29a", "真信徒虽有软弱跌倒，三一神必以恩典与圣道保守到底不至失落。"),
    ]
    emos = ["🔑", "⚖️", "🌟", "🛡️", "🕯️", "🌱", "✝️", "💎", "📢", "🎯", "💔", "📜", "🕊️", "🔥", "🤝", "⚓", "🧭", "👑", "✨", "🌿"]
    items = []
    idx = 0
    for hid, _, _, col, _ in heads:
        for rng, sub_t, kw, lo, hi in DORT_SUB[hid]:
            items.append({
                "id": f"dort-{hid}-{lo}",
                "num": rng,
                "short": sub_t,
                "title": f"{sub_t}（第{rng}条）",
                "key": kw,
                "emo": emos[idx % len(emos)],
                "col": col,
                "band": hid,
            })
            idx += 1
    bands = [{"id": hid, "title": t, "sub": sub, "col": col, "desc": desc} for hid, t, sub, col, desc in heads]
    return _render_mm("mm-dort", "多特信经五大要点 · 五模式图标记忆图", "4 项教义 · 20 主题块", items, bands, "mm-dort")

def creeds_mm5():
    items = []
    ap_short = {
        1: "全能父神创造主", 2: "独生子耶稣我主", 3: "圣灵感孕童女生", 4: "彼拉多手下受难",
        5: "降在阴间三日复活", 6: "升天坐父神右边", 7: "再来审判活人死人", 8: "我信圣灵",
        9: "圣而公教会圣徒相通", 10: "我信罪得赦免", 11: "我信身体复活", 12: "我信永生阿们"
    }
    for n in range(1, 13):
        items.append({
            "id": f"ap-a{n}", "num": f"使{n}", "short": ap_short[n],
            "title": f"使徒信经 第{n}条 · {ap_short[n]}",
            "key": "洗礼的信经 · 三一救赎骨架", "emo": t87.AP.get(n, "🕊️"),
            "col": "#5aa9e6", "band": "ap"
        })
    ni_short = [
        ("ni-a1", "尼1", "独一全能父神"), ("ni-a2", "尼2", "独一主耶稣基督"),
        ("ni-a4", "尼3", "与父同质非受造"), ("ni-a6", "尼4", "为我降世道成肉身"),
        ("ni-a8", "尼5", "受死复活升天再来"), ("ni-a10", "尼6", "赐生命之主圣灵"),
        ("ni-a12", "尼7", "圣公教会洗礼永生"),
    ]
    ni_emo = ["👑", "✝️", "💎", "🕊️", "☀️", "🔥", "⛪"]
    for i, (aid, num, st) in enumerate(ni_short):
        items.append({
            "id": aid, "num": num, "short": st,
            "title": f"尼西亚信经 · {st}", "key": "大公会议护教 · 同质(homoousios)",
            "emo": ni_emo[i], "col": "#d4af37", "band": "ni"
        })
    at_short = [
        ("A", "救恩与大公信仰"), ("B", "一体三位不混淆"), ("C", "三格同永恒全能"),
        ("D", "父子灵位格区分"), ("E", "三一总结必信"), ("F", "道成肉身二性一位"),
        ("G", "完全神性完全人性"), ("H", "一基督不混不分"), ("I", "受苦复活升天审判"),
        ("J", "复活交账与永生"), ("K", "大公信仰结语"),
    ]
    for g, st in at_short:
        items.append({
            "id": f"at-g{g}", "num": f"亚{g}", "short": st,
            "title": f"亚他那修信经 {g}组 · {st}", "key": "教导三一与基督二性的护栏",
            "emo": t87.AT.get(g, "🛡️"), "col": "#a78bfa", "band": "at"
        })
    bands = [
        {"id": "ap", "title": "使徒信经（12 条）", "sub": "洗礼的信经", "col": "#5aa9e6", "desc": "简洁宣告圣父创造、圣子救赎、圣灵成圣与教会永生，是海德堡要理问答主日7–22的骨架。"},
        {"id": "ni", "title": "尼西亚信经（4 段）", "sub": "325/381 大公会议", "col": "#d4af37", "desc": "抵挡亚流异端，以「与父同质」确立基督与圣灵完全的神性（BC 第9–11条引用）。"},
        {"id": "at", "title": "亚他那修信经（42 点·11 组）", "sub": "三一与基督论护栏", "col": "#a78bfa", "desc": "精确划定三位一体与神人二性一位的边界，防止形态论、三神论与基督论错谬。"},
    ]
    return _render_mm("mm-creeds", "三大普世信经 · 五模式图标记忆图", "3 信经 · 30 锚点 · 一屏总览", items, bands, "mm-creeds")
