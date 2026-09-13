import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_bni_dna_presentation(output_path="BNI_標竿區域關鍵_DnA.pptx"):
    prs = Presentation()
    # 16:9 Widescreen (13.333 x 7.5 inches)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Color Palette
    BNI_RED = RGBColor(209, 32, 49)        # #d12031
    DARK_TEXT = RGBColor(26, 37, 48)       # #1a2530
    MUTED_TEXT = RGBColor(90, 110, 127)    # #5a6e7f
    GOLD_ACCENT = RGBColor(182, 123, 18)   # #b67b12
    BG_CARD = RGBColor(248, 249, 251)      # #f8f9fb
    BORDER_COLOR = RGBColor(218, 225, 233) # #dae1e9
    WHITE = RGBColor(255, 255, 255)
    CARD_TOP_BAR = RGBColor(209, 32, 49)

    FONT_MAIN = "Microsoft JhengHei"

    bg_img_path = "bnilogo.png"

    def setup_bg(slide):
        if os.path.exists(bg_img_path):
            slide.shapes.add_picture(bg_img_path, 0, 0, width=prs.slide_width, height=prs.slide_height)

    def add_header(slide, title_text, category_text="BNI 標竿區域戰略指南"):
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.5), Inches(1.1))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p_cat = tf.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.name = FONT_MAIN
        p_cat.font.size = Pt(13)
        p_cat.font.bold = True
        p_cat.font.color.rgb = GOLD_ACCENT

        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.name = FONT_MAIN
        p_title.font.size = Pt(32)
        p_title.font.bold = True
        p_title.font.color.rgb = BNI_RED

    # ====================================================
    # SLIDE 1: Cover (封面頁)
    # ====================================================
    slide1 = prs.slides.add_slide(blank_layout)
    setup_bg(slide1)

    cover_card = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5))
    cover_card.fill.solid()
    cover_card.fill.fore_color.rgb = WHITE
    cover_card.line.color.rgb = BORDER_COLOR
    cover_card.line.width = Pt(1.5)

    tf1 = cover_card.text_frame
    tf1.word_wrap = True
    tf1.margin_left = Inches(0.8)
    tf1.margin_top = Inches(0.7)

    p1_sub = tf1.paragraphs[0]
    p1_sub.text = "BNI REGIONAL STRATEGY & SUCCESSION MODEL"
    p1_sub.font.name = FONT_MAIN
    p1_sub.font.size = Pt(16)
    p1_sub.font.bold = True
    p1_sub.font.color.rgb = GOLD_ACCENT

    p1_title = tf1.add_paragraph()
    p1_title.space_before = Pt(10)
    p1_title.text = "標竿區域的關鍵 — DnA"
    p1_title.font.name = FONT_MAIN
    p1_title.font.size = Pt(44)
    p1_title.font.bold = True
    p1_title.font.color.rgb = BNI_RED

    p1_desc = tf1.add_paragraph()
    p1_desc.space_before = Pt(16)
    p1_desc.text = "打造持續增長與傳承的強大區域生態圈"
    p1_desc.font.name = FONT_MAIN
    p1_desc.font.size = Pt(22)
    p1_desc.font.color.rgb = DARK_TEXT

    p1_tags = tf1.add_paragraph()
    p1_tags.space_before = Pt(24)
    p1_tags.text = "❖ 人才培育  |  ❖ 開放與過濾系統  |  ❖ 長期承諾  |  ❖ 接班傳承"
    p1_tags.font.name = FONT_MAIN
    p1_tags.font.size = Pt(15)
    p1_tags.font.color.rgb = MUTED_TEXT

    # ====================================================
    # SLIDE 2: 核心三大架構 (Overview)
    # ====================================================
    slide2 = prs.slides.add_slide(blank_layout)
    setup_bg(slide2)
    add_header(slide2, "標竿區域的三大核心關鍵")

    pillars = [
        ("01. 人才培育", "蔥油餅鍋三層人才理論", [
            "• 建立多層級人才成長階梯",
            "• 分層培養，精準授權",
            "• 熱鍋效應烘焙優秀領袖"
        ]),
        ("02. 雙軌系統", "開放系統 + 過濾系統", [
            "• 開放：吸納外部新穎資源與思維",
            "• 過濾：堅持價值觀與高標準品質",
            "• 保持區域創新動能與穩定度"
        ]),
        ("03. 團隊信念", "長期主義 / 承諾 / 確認上陣", [
            "• 深耕區域生態與信任網絡",
            "• 言出必行，堅守夥伴承諾",
            "• 隨時準備就緒，使命必達"
        ])
    ]

    card_w = Inches(3.6)
    card_h = Inches(4.7)
    start_x = Inches(0.8)
    gap_x = Inches(0.26)
    card_y = Inches(1.8)

    for i, (p_num, p_sub, p_bullets) in enumerate(pillars):
        cx = start_x + i * (card_w + gap_x)
        c = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, card_y, card_w, card_h)
        c.fill.solid()
        c.fill.fore_color.rgb = WHITE
        c.line.color.rgb = BORDER_COLOR
        c.line.width = Pt(1.5)

        # Top indicator bar
        bar = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE, cx, card_y, card_w, Inches(0.12))
        bar.fill.solid()
        bar.fill.fore_color.rgb = BNI_RED
        bar.line.fill.background()

        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.3)
        tf.margin_top = Inches(0.4)

        p1 = tf.paragraphs[0]
        p1.text = p_num
        p1.font.name = FONT_MAIN
        p1.font.size = Pt(22)
        p1.font.bold = True
        p1.font.color.rgb = BNI_RED

        p2 = tf.add_paragraph()
        p2.space_before = Pt(6)
        p2.text = p_sub
        p2.font.name = FONT_MAIN
        p2.font.size = Pt(16)
        p2.font.bold = True
        p2.font.color.rgb = DARK_TEXT

        p_div = tf.add_paragraph()
        p_div.space_before = Pt(8)
        p_div.text = "------------------------------------"
        p_div.font.size = Pt(8)
        p_div.font.color.rgb = BORDER_COLOR

        for bullet in p_bullets:
            pb = tf.add_paragraph()
            pb.space_before = Pt(10)
            pb.text = bullet
            pb.font.name = FONT_MAIN
            pb.font.size = Pt(14)
            pb.font.color.rgb = DARK_TEXT

    # ====================================================
    # SLIDE 3: 關鍵 1 - 人才培育 (蔥油餅鍋理論)
    # ====================================================
    slide3 = prs.slides.add_slide(blank_layout)
    setup_bg(slide3)
    add_header(slide3, "關鍵 1：人才培育 — 蔥油餅鍋三層人才理論")

    # Left Card: 3 Layers
    layers_card = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(6.8), Inches(4.8))
    layers_card.fill.solid()
    layers_card.fill.fore_color.rgb = WHITE
    layers_card.line.color.rgb = BORDER_COLOR
    layers_card.line.width = Pt(1.5)

    tf_l = layers_card.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = tf_l.margin_right = Inches(0.4)
    tf_l.margin_top = Inches(0.4)

    p_lt = tf_l.paragraphs[0]
    p_lt.text = "三層人才架構解析"
    p_lt.font.name = FONT_MAIN
    p_lt.font.size = Pt(20)
    p_lt.font.bold = True
    p_lt.font.color.rgb = BNI_RED

    layers_data = [
        ("【頂層】核心領袖階層", "引導區域戰略與方向，塑造良好團隊文化與榜樣。"),
        ("【中層】中堅幹部階層", "承上啟下、連結分會，確保各項決策落地執行。"),
        ("【基層】潛力新秀階層", "廣大基層夥伴，提供學習與成長舞台，源源不絕注入動能。")
    ]

    for title, desc in layers_data:
        pt = tf_l.add_paragraph()
        pt.space_before = Pt(14)
        pt.text = title
        pt.font.name = FONT_MAIN
        pt.font.size = Pt(16)
        pt.font.bold = True
        pt.font.color.rgb = DARK_TEXT

        pd = tf_l.add_paragraph()
        pd.space_before = Pt(4)
        pd.text = desc
        pd.font.name = FONT_MAIN
        pd.font.size = Pt(13)
        pd.font.color.rgb = MUTED_TEXT

    # Right Card: The Hot Pot Concept
    pot_card = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.8), Inches(1.8), Inches(4.7), Inches(4.8))
    pot_card.fill.solid()
    pot_card.fill.fore_color.rgb = BG_CARD
    pot_card.line.color.rgb = GOLD_ACCENT
    pot_card.line.width = Pt(1.5)

    tf_p = pot_card.text_frame
    tf_p.word_wrap = True
    tf_p.margin_left = tf_p.margin_right = Inches(0.4)
    tf_p.margin_top = Inches(0.4)

    p_pt = tf_p.paragraphs[0]
    p_pt.text = "★ 「熱鍋效應」核心心法"
    p_pt.font.name = FONT_MAIN
    p_pt.font.size = Pt(20)
    p_pt.font.bold = True
    p_pt.font.color.rgb = GOLD_ACCENT

    pot_points = [
        "1. 鍋熱了，餅才會香",
        "營造高熱情、高標準的區域環境，讓新人融入即被感染。",
        "2. 翻面烘焙，全面賦能",
        "透過輪調與多樣任務（學、做、教），讓人才各維度成熟。",
        "3. 頂層持續輸出，底層不斷補充",
        "保持階梯流動，避免人才斷層，實現區域永續熟成。"
    ]

    for i in range(0, len(pot_points), 2):
        head = pot_points[i]
        body = pot_points[i+1]

        pth = tf_p.add_paragraph()
        pth.space_before = Pt(12)
        pth.text = head
        pth.font.name = FONT_MAIN
        pth.font.size = Pt(15)
        pth.font.bold = True
        pth.font.color.rgb = DARK_TEXT

        ptb = tf_p.add_paragraph()
        ptb.space_before = Pt(2)
        ptb.text = body
        ptb.font.name = FONT_MAIN
        ptb.font.size = Pt(13)
        ptb.font.color.rgb = MUTED_TEXT

    # ====================================================
    # SLIDE 4: 關鍵 2 & 3 - 系統運作與團隊承諾
    # ====================================================
    slide4 = prs.slides.add_slide(blank_layout)
    setup_bg(slide4)
    add_header(slide4, "關鍵 2 & 3：雙軌系統與團隊承諾")

    # Left Box: Open + Filtering System
    left_c = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    left_c.fill.solid()
    left_c.fill.fore_color.rgb = WHITE
    left_c.line.color.rgb = BORDER_COLOR
    left_c.line.width = Pt(1.5)

    tf_lc = left_c.text_frame
    tf_lc.word_wrap = True
    tf_lc.margin_left = tf_lc.margin_right = Inches(0.4)
    tf_lc.margin_top = Inches(0.4)

    p_lc_t = tf_lc.paragraphs[0]
    p_lc_t.text = "2. 開放系統 + 過濾系統"
    p_lc_t.font.name = FONT_MAIN
    p_lc_t.font.size = Pt(20)
    p_lc_t.font.bold = True
    p_lc_t.font.color.rgb = BNI_RED

    lc_items = [
        ("🌐 開放系統 (Open System)", "包容與多元引進", "保持對外開放心態，積極導入新型產業資源、外部專業思維與優質企業家，確保區域具備源源不絕的創新動能。"),
        ("🔍 過濾系統 (Filtering System)", "品質與價值把關", "堅持 BNI 核心價值觀與高標準審查機制。適度過濾不合適的行為與觀念，守護區域健康文化與優質商譽。")
    ]

    for title, tag, body in lc_items:
        p_t = tf_lc.add_paragraph()
        p_t.space_before = Pt(14)
        p_t.text = f"{title} · {tag}"
        p_t.font.name = FONT_MAIN
        p_t.font.size = Pt(15)
        p_t.font.bold = True
        p_t.font.color.rgb = DARK_TEXT

        p_b = tf_lc.add_paragraph()
        p_b.space_before = Pt(4)
        p_b.text = body
        p_b.font.name = FONT_MAIN
        p_b.font.size = Pt(13)
        p_b.font.color.rgb = MUTED_TEXT

    # Right Box: Commitment & Action
    right_c = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8))
    right_c.fill.solid()
    right_c.fill.fore_color.rgb = WHITE
    right_c.line.color.rgb = BORDER_COLOR
    right_c.line.width = Pt(1.5)

    tf_rc = right_c.text_frame
    tf_rc.word_wrap = True
    tf_rc.margin_left = tf_rc.margin_right = Inches(0.4)
    tf_rc.margin_top = Inches(0.4)

    p_rc_t = tf_rc.paragraphs[0]
    p_rc_t.text = "3. 長期(主義) / 承諾 / 確認上陣"
    p_rc_t.font.name = FONT_MAIN
    p_rc_t.font.size = Pt(20)
    p_rc_t.font.bold = True
    p_rc_t.font.color.rgb = BNI_RED

    rc_items = [
        ("⏳ 長期主義", "深耕長遠效益，不急功近利，建立永續發展之基石。"),
        ("🤝 堅守承諾", "言出必行，對團隊、對會員、對區域展現高度誠信與責任感。"),
        ("⚔️ 確認上陣", "隨時保持戰鬥狀態，接受任務即全力以赴，發揮極致執行力。")
    ]

    for title, body in rc_items:
        p_t = tf_rc.add_paragraph()
        p_t.space_before = Pt(14)
        p_t.text = title
        p_t.font.name = FONT_MAIN
        p_t.font.size = Pt(16)
        p_t.font.bold = True
        p_t.font.color.rgb = DARK_TEXT

        p_b = tf_rc.add_paragraph()
        p_b.space_before = Pt(4)
        p_b.text = body
        p_b.font.name = FONT_MAIN
        p_b.font.size = Pt(13)
        p_b.font.color.rgb = MUTED_TEXT

    # ====================================================
    # SLIDE 5: 組織架構與接班梯隊 (區董與接班心法)
    # ====================================================
    slide5 = prs.slides.add_slide(blank_layout)
    setup_bg(slide5)
    add_header(slide5, "標竿區域落地方案 — 組織規模與接班梯隊")

    # Card 1: 5位區董 (3~5分會)
    c1 = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    c1.fill.solid()
    c1.fill.fore_color.rgb = WHITE
    c1.line.color.rgb = BORDER_COLOR
    c1.line.width = Pt(1.5)

    tf1 = c1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_right = Inches(0.4)
    tf1.margin_top = Inches(0.4)

    p1t = tf1.paragraphs[0]
    p1t.text = "★ 區域領導編制：5位 區董"
    p1t.font.name = FONT_MAIN
    p1t.font.size = Pt(20)
    p1t.font.bold = True
    p1t.font.color.rgb = BNI_RED

    dir_details = [
        ("責任轄區範圍", "每位區董負責督導與帶領 3 ~ 5 個分會"),
        ("區域總體規模", "打造涵蓋 15 ~ 25 個分會的高產效標竿大區域"),
        ("核心管理職責", "統籌區域資源、輔導分會發展、進行跨分會商務合作整合")
    ]

    for title, desc in dir_details:
        pt = tf1.add_paragraph()
        pt.space_before = Pt(16)
        pt.text = f"• {title}"
        pt.font.name = FONT_MAIN
        pt.font.size = Pt(15)
        pt.font.bold = True
        pt.font.color.rgb = DARK_TEXT

        pd = tf1.add_paragraph()
        pd.space_before = Pt(4)
        pd.text = desc
        pd.font.name = FONT_MAIN
        pd.font.size = Pt(13)
        pd.font.color.rgb = MUTED_TEXT

    # Card 2: 學做教做教教做接班人
    c2 = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8))
    c2.fill.solid()
    c2.fill.fore_color.rgb = WHITE
    c2.line.color.rgb = BORDER_COLOR
    c2.line.width = Pt(1.5)

    tf2 = c2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_right = Inches(0.4)
    tf2.margin_top = Inches(0.4)

    p2t = tf2.paragraphs[0]
    p2t.text = "★ 接班人培育：學 · 做 · 教做 · 教教做"
    p2t.font.name = FONT_MAIN
    p2t.font.size = Pt(20)
    p2t.font.bold = True
    p2t.font.color.rgb = BNI_RED

    steps = [
        ("第一階段：【學】", "謙卑學習標準 SOP，歸零累積商業與領導基石。"),
        ("第二階段：【做】", "親身實踐執行，在實戰中磨練領導能力與解決問題。"),
        ("第三階段：【教做】", "手把手帶領下一代幹部，傳授實戰經驗與心法。"),
        ("第四階段：【教教做】", "培育「能教導別人的導師」，完成世代接班傳承閉環！")
    ]

    for stage, body in steps:
        pt = tf2.add_paragraph()
        pt.space_before = Pt(10)
        pt.text = stage
        pt.font.name = FONT_MAIN
        pt.font.size = Pt(15)
        pt.font.bold = True
        pt.font.color.rgb = GOLD_ACCENT

        pb = tf2.add_paragraph()
        pb.space_before = Pt(2)
        pb.text = body
        pb.font.name = FONT_MAIN
        pb.font.size = Pt(13)
        pb.font.color.rgb = DARK_TEXT

    # Save presentation
    prs.save(output_path)
    print(f"Successfully generated: {output_path}")

if __name__ == "__main__":
    create_bni_dna_presentation()
