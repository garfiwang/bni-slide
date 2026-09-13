import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_strict_user_text_presentation(output_path="BNI_標竿區域關鍵_DnA_純內文版.pptx"):
    prs = Presentation()
    # 16:9 Widescreen (13.333 x 7.5 inches)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # BNI Palette
    BNI_RED = RGBColor(209, 32, 49)        # #d12031
    DARK_TEXT = RGBColor(26, 37, 48)       # #1a2530
    GOLD_ACCENT = RGBColor(182, 123, 18)   # #b67b12
    BG_CARD = RGBColor(248, 249, 251)      # #f8f9fb
    BORDER_COLOR = RGBColor(218, 225, 233) # #dae1e9
    WHITE = RGBColor(255, 255, 255)

    FONT_MAIN = "Microsoft JhengHei"
    bg_img_path = "bnilogo.png"

    slide = prs.slides.add_slide(blank_layout)

    # Slide Background
    if os.path.exists(bg_img_path):
        slide.shapes.add_picture(bg_img_path, 0, 0, width=prs.slide_width, height=prs.slide_height)

    # ----------------------------------------------------
    # 1. TITLE (Only User's Exact Title)
    # ----------------------------------------------------
    tb_title = slide.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(11.733), Inches(1.0))
    tf_t = tb_title.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0

    p_title = tf_t.paragraphs[0]
    p_title.text = "標竿區域的關鍵—DnA"
    p_title.font.name = FONT_MAIN
    p_title.font.size = Pt(36)
    p_title.font.bold = True
    p_title.font.color.rgb = BNI_RED

    # ----------------------------------------------------
    # 2. TOP ROW (3 Cards for Items 1, 2, 3)
    # ----------------------------------------------------
    card_w = Inches(3.7)
    card_h = Inches(2.2)
    start_x = Inches(0.8)
    gap_x = Inches(0.3)
    start_y = Inches(1.8)

    # Card 1: 1. 人才培育 / 蔥油餅鍋三層人才理論
    c1 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, start_x, start_y, card_w, card_h)
    c1.fill.solid()
    c1.fill.fore_color.rgb = WHITE
    c1.line.color.rgb = BORDER_COLOR
    c1.line.width = Pt(1.5)

    bar1 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, start_x, start_y, card_w, Inches(0.1))
    bar1.fill.solid()
    bar1.fill.fore_color.rgb = BNI_RED
    bar1.line.fill.background()

    tf1 = c1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_right = Inches(0.3)
    tf1.margin_top = Inches(0.3)

    p1_1 = tf1.paragraphs[0]
    p1_1.text = "1. 人才培育"
    p1_1.font.name = FONT_MAIN
    p1_1.font.size = Pt(22)
    p1_1.font.bold = True
    p1_1.font.color.rgb = BNI_RED

    p1_2 = tf1.add_paragraph()
    p1_2.space_before = Pt(14)
    p1_2.text = "蔥油餅鍋三層人才理論"
    p1_2.font.name = FONT_MAIN
    p1_2.font.size = Pt(17)
    p1_2.font.bold = True
    p1_2.font.color.rgb = DARK_TEXT

    # Card 2: 2. 開放系统+過濾系統
    x2 = start_x + (card_w + gap_x)
    c2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x2, start_y, card_w, card_h)
    c2.fill.solid()
    c2.fill.fore_color.rgb = WHITE
    c2.line.color.rgb = BORDER_COLOR
    c2.line.width = Pt(1.5)

    bar2 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x2, start_y, card_w, Inches(0.1))
    bar2.fill.solid()
    bar2.fill.fore_color.rgb = BNI_RED
    bar2.line.fill.background()

    tf2 = c2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_right = Inches(0.3)
    tf2.margin_top = Inches(0.3)

    p2_1 = tf2.paragraphs[0]
    p2_1.text = "2. 開放系统+過濾系統"
    p2_1.font.name = FONT_MAIN
    p2_1.font.size = Pt(22)
    p2_1.font.bold = True
    p2_1.font.color.rgb = BNI_RED

    # Card 3: 3. 長期(主義）/承諾/確認上陣
    x3 = start_x + 2 * (card_w + gap_x)
    c3 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x3, start_y, card_w, card_h)
    c3.fill.solid()
    c3.fill.fore_color.rgb = WHITE
    c3.line.color.rgb = BORDER_COLOR
    c3.line.width = Pt(1.5)

    bar3 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x3, start_y, card_w, Inches(0.1))
    bar3.fill.solid()
    bar3.fill.fore_color.rgb = BNI_RED
    bar3.line.fill.background()

    tf3 = c3.text_frame
    tf3.word_wrap = True
    tf3.margin_left = tf3.margin_right = Inches(0.3)
    tf3.margin_top = Inches(0.3)

    p3_1 = tf3.paragraphs[0]
    p3_1.text = "3. 長期(主義）/承諾/確認上陣"
    p3_1.font.name = FONT_MAIN
    p3_1.font.size = Pt(20)
    p3_1.font.bold = True
    p3_1.font.color.rgb = BNI_RED

    # ----------------------------------------------------
    # 3. BOTTOM ROW (2 Cards for Items 4 & 5)
    # ----------------------------------------------------
    bot_y = Inches(4.3)
    bot_h = Inches(2.2)
    bot_w = Inches(5.7)
    gap_bot = Inches(0.33)

    # Card 4: 5位 區董(3〜5個分會)
    c4 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, start_x, bot_y, bot_w, bot_h)
    c4.fill.solid()
    c4.fill.fore_color.rgb = WHITE
    c4.line.color.rgb = BORDER_COLOR
    c4.line.width = Pt(1.5)

    tf4 = c4.text_frame
    tf4.word_wrap = True
    tf4.margin_left = tf4.margin_right = Inches(0.4)
    tf4.margin_top = Inches(0.7)

    p4 = tf4.paragraphs[0]
    p4.text = "★ 5位 區董(3〜5個分會)"
    p4.font.name = FONT_MAIN
    p4.font.size = Pt(24)
    p4.font.bold = True
    p4.font.color.rgb = DARK_TEXT

    # Card 5: 學做教做教教做接班人
    x5 = start_x + bot_w + gap_bot
    c5 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x5, bot_y, bot_w, bot_h)
    c5.fill.solid()
    c5.fill.fore_color.rgb = BG_CARD
    c5.line.color.rgb = GOLD_ACCENT
    c5.line.width = Pt(1.5)

    tf5 = c5.text_frame
    tf5.word_wrap = True
    tf5.margin_left = tf5.margin_right = Inches(0.4)
    tf5.margin_top = Inches(0.7)

    p5 = tf5.paragraphs[0]
    p5.text = "★ 學做教做教教做接班人"
    p5.font.name = FONT_MAIN
    p5.font.size = Pt(24)
    p5.font.bold = True
    p5.font.color.rgb = GOLD_ACCENT

    prs.save(output_path)
    print(f"Successfully generated strict text PPTX: {output_path}")

if __name__ == "__main__":
    create_strict_user_text_presentation()
