import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_single_slide_bni_presentation(output_path="BNI_標竿區域關鍵_DnA_單頁版.pptx"):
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

    FONT_MAIN = "Microsoft JhengHei"
    bg_img_path = "bnilogo.png"

    slide = prs.slides.add_slide(blank_layout)

    # Set background image
    if os.path.exists(bg_img_path):
        slide.shapes.add_picture(bg_img_path, 0, 0, width=prs.slide_width, height=prs.slide_height)

    # ----------------------------------------------------
    # HEADER AREA (Top)
    # ----------------------------------------------------
    tb_head = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(1.1))
    tf_h = tb_head.text_frame
    tf_h.word_wrap = True
    tf_h.margin_left = tf_h.margin_top = tf_h.margin_right = tf_h.margin_bottom = 0

    p_cat = tf_h.paragraphs[0]
    p_cat.text = "BNI REGIONAL STRATEGY · 區域發展與傳承藍圖"
    p_cat.font.name = FONT_MAIN
    p_cat.font.size = Pt(11)
    p_cat.font.bold = True
    p_cat.font.color.rgb = GOLD_ACCENT

    p_title = tf_h.add_paragraph()
    p_title.text = "標竿區域的關鍵 — DnA"
    p_title.font.name = FONT_MAIN
    p_title.font.size = Pt(28)
    p_title.font.bold = True
    p_title.font.color.rgb = BNI_RED

    # ----------------------------------------------------
    # SECTION 1: THREE PILLARS GRID (3 Columns)
    # ----------------------------------------------------
    col_w = Inches(3.7)
    col_h = Inches(3.2)
    start_x = Inches(0.8)
    gap_x = Inches(0.25)
    start_y = Inches(1.5)

    columns_data = [
        ("1. 人才培育", "蔥油餅鍋三層人才理論", [
            ("【頂層 Core】", "核心領袖：戰略引導與文化塑造"),
            ("【中層 Pillar】", "中堅幹部：承上啟下與落地執行"),
            ("【基層 Base】", "潛力新秀：學習成長與動能注入"),
            ("★ 「熱鍋效應」", "營造高熱情環境，烘焙成熟人才")
        ]),
        ("2. 雙軌系統", "開放系統 + 過濾系統", [
            ("🌐 開放系統", "包容與多元引進"),
            ("", "吸納外部資源、新型產業與跨界人才"),
            ("🔍 過濾系統", "品質與價值把關"),
            ("", "堅持 BNI 核心價值觀與高標準審查")
        ]),
        ("3. 團隊信念", "長期主義 / 承諾 / 確認上陣", [
            ("⏳ 長期主義", "深耕長遠效益，建立永續基石"),
            ("🤝 堅守承諾", "言出必行，建立高度團隊信任"),
            ("⚔️ 確認上陣", "隨時保持戰鬥狀態，使命必達"),
            ("❖ 核心文化", "以誠信與極致執行力攜手共創")
        ])
    ]

    for idx, (col_title, col_sub, col_bullets) in enumerate(columns_data):
        cx = start_x + idx * (col_w + gap_x)
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, start_y, col_w, col_h)
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = BORDER_COLOR
        card.line.width = Pt(1.2)

        # Red top accent line
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, cx, start_y, col_w, Inches(0.08))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = BNI_RED
        top_bar.line.fill.background()

        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.22)
        tf.margin_top = Inches(0.22)

        p1 = tf.paragraphs[0]
        p1.text = col_title
        p1.font.name = FONT_MAIN
        p1.font.size = Pt(17)
        p1.font.bold = True
        p1.font.color.rgb = BNI_RED

        p2 = tf.add_paragraph()
        p2.space_before = Pt(2)
        p2.text = col_sub
        p2.font.name = FONT_MAIN
        p2.font.size = Pt(13)
        p2.font.bold = True
        p2.font.color.rgb = DARK_TEXT

        p_div = tf.add_paragraph()
        p_div.space_before = Pt(4)
        p_div.text = "----------------------------------"
        p_div.font.size = Pt(7)
        p_div.font.color.rgb = BORDER_COLOR

        for tag, detail in col_bullets:
            p_item = tf.add_paragraph()
            p_item.space_before = Pt(4)
            
            if tag:
                run_tag = p_item.add_run()
                run_tag.text = f"{tag} "
                run_tag.font.name = FONT_MAIN
                run_tag.font.size = Pt(11)
                run_tag.font.bold = True
                run_tag.font.color.rgb = GOLD_ACCENT if "★" in tag or "❖" in tag else DARK_TEXT

            run_det = p_item.add_run()
            run_det.text = detail
            run_det.font.name = FONT_MAIN
            run_det.font.size = Pt(10.5)
            run_det.font.color.rgb = DARK_TEXT if tag else MUTED_TEXT

    # ----------------------------------------------------
    # SECTION 2: EXECUTIVE STRUCTURE & SUCCESSION (Bottom Row)
    # ----------------------------------------------------
    bot_y = Inches(4.85)
    bot_h = Inches(1.95)

    # Left Bottom Box: 5位 區董 (3~5分會)
    b_left = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), bot_y, Inches(5.6), bot_h)
    b_left.fill.solid()
    b_left.fill.fore_color.rgb = WHITE
    b_left.line.color.rgb = BORDER_COLOR
    b_left.line.width = Pt(1.2)

    tf_bl = b_left.text_frame
    tf_bl.word_wrap = True
    tf_bl.margin_left = tf_bl.margin_right = Inches(0.3)
    tf_bl.margin_top = Inches(0.2)

    p_bl_t = tf_bl.paragraphs[0]
    p_bl_t.text = "★ 區域組織架構：5位 區董"
    p_bl_t.font.name = FONT_MAIN
    p_bl_t.font.size = Pt(16)
    p_bl_t.font.bold = True
    p_bl_t.font.color.rgb = BNI_RED

    bl_items = [
        "• 責任分工：每位區董負責督導與帶領 3 ~ 5 個分會",
        "• 區域規模：發揮區域綜效，打造 15 ~ 25 個分會生態圈",
        "• 管理核心：資源整合、輔導分會、推動跨分會商務合作"
    ]

    for item in bl_items:
        p = tf_bl.add_paragraph()
        p.space_before = Pt(4)
        p.text = item
        p.font.name = FONT_MAIN
        p.font.size = Pt(11)
        p.font.color.rgb = DARK_TEXT

    # Right Bottom Box: 學做教做教教做接班人
    b_right = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.6), bot_y, Inches(5.9), bot_h)
    b_right.fill.solid()
    b_right.fill.fore_color.rgb = BG_CARD
    b_right.line.color.rgb = GOLD_ACCENT
    b_right.line.width = Pt(1.2)

    tf_br = b_right.text_frame
    tf_br.word_wrap = True
    tf_br.margin_left = tf_br.margin_right = Inches(0.3)
    tf_br.margin_top = Inches(0.2)

    p_br_t = tf_br.paragraphs[0]
    p_br_t.text = "★ 接班人培育梯隊：學 · 做 · 教做 · 教教做"
    p_br_t.font.name = FONT_MAIN
    p_br_t.font.size = Pt(16)
    p_br_t.font.bold = True
    p_br_t.font.color.rgb = GOLD_ACCENT

    br_steps = [
        ("【學】謙卑學習", "歸零掌握標準 SOP 與商業基石"),
        ("【做】親身實踐", "實戰磨練領導力與問題解決力"),
        ("【教做】傳承指導", "手把手帶領下一代幹部成長"),
        ("【教教做】培育導師", "培育導師進行世代交替，完成傳承閉環")
    ]

    for stage, desc in br_steps:
        p = tf_br.add_paragraph()
        p.space_before = Pt(3)

        r1 = p.add_run()
        r1.text = f"{stage} ： "
        r1.font.name = FONT_MAIN
        r1.font.size = Pt(11)
        r1.font.bold = True
        r1.font.color.rgb = BNI_RED

        r2 = p.add_run()
        r2.text = desc
        r2.font.name = FONT_MAIN
        r2.font.size = Pt(10.5)
        r2.font.color.rgb = DARK_TEXT

    prs.save(output_path)
    print(f"Successfully generated single slide PPTX: {output_path}")

if __name__ == "__main__":
    create_single_slide_bni_presentation()
