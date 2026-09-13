import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_bni_presentation(output_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Color definitions
    COLOR_BNI_RED = RGBColor(209, 32, 49)      # #D12031 BNI Red
    COLOR_DARK_TEXT = RGBColor(26, 37, 48)     # #1A2530 Charcoal text
    COLOR_MUTED_TEXT = RGBColor(90, 95, 105)   # #5A5F69 Muted text
    COLOR_GOLD = RGBColor(182, 123, 18)        # #B67B12 Amber/Gold
    COLOR_WHITE = RGBColor(255, 255, 255)
    
    # Card Background Colors
    COLOR_BEFORE_BG = RGBColor(243, 244, 246)  # Light cool gray
    COLOR_BEFORE_BORDER = RGBColor(209, 213, 219)
    COLOR_AFTER_BG = RGBColor(254, 242, 242)   # Soft red glow
    COLOR_AFTER_BORDER = RGBColor(248, 113, 113)

    bg_image_path = 'bnilogo.png'

    def add_bg(slide):
        slide.shapes.add_picture(bg_image_path, 0, 0, width=prs.slide_width, height=prs.slide_height)

    blank_layout = prs.slide_layouts[6]

    # ==========================================
    # SLIDE 1: Cover Slide
    # ==========================================
    slide1 = prs.slides.add_slide(blank_layout)
    add_bg(slide1)

    # Main Card Box
    cover_card = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(1.8), Inches(10.333), Inches(4.2))
    cover_card.fill.solid()
    cover_card.fill.fore_color.rgb = COLOR_WHITE
    cover_card.line.color.rgb = COLOR_BNI_RED
    cover_card.line.width = Pt(2)

    # Tag / Category
    tag_box = slide1.shapes.add_textbox(Inches(2.0), Inches(2.2), Inches(9.333), Inches(0.5))
    tf_tag = tag_box.text_frame
    tf_tag.word_wrap = True
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = "BNI 商業價值對比簡報"
    p_tag.font.name = "PingFang TC"
    p_tag.font.size = Pt(16)
    p_tag.font.bold = True
    p_tag.font.color.rgb = COLOR_GOLD

    # Main Title
    title_box = slide1.shapes.add_textbox(Inches(2.0), Inches(2.7), Inches(9.333), Inches(1.2))
    tf_title = title_box.text_frame
    tf_title.word_wrap = True
    p_title = tf_title.paragraphs[0]
    p_title.text = "從「單打獨鬥」走向「團隊合作」"
    p_title.font.name = "PingFang TC"
    p_title.font.size = Pt(36)
    p_title.font.bold = True
    p_title.font.color.rgb = COLOR_BNI_RED

    # Subtitle
    sub_box = slide1.shapes.add_textbox(Inches(2.0), Inches(4.0), Inches(9.333), Inches(1.5))
    tf_sub = sub_box.text_frame
    tf_sub.word_wrap = True
    p_sub = tf_sub.paragraphs[0]
    p_sub.text = "超越傳統商務痛點 ‧ 迎向跨界創新整合與長期共贏"
    p_sub.font.name = "PingFang TC"
    p_sub.font.size = Pt(20)
    p_sub.font.color.rgb = COLOR_DARK_TEXT

    p_sub2 = tf_sub.add_paragraph()
    p_sub2.text = "Before & After 商業模式升級對比"
    p_sub2.font.name = "PingFang TC"
    p_sub2.font.size = Pt(15)
    p_sub2.font.color.rgb = COLOR_MUTED_TEXT
    p_sub2.space_before = Pt(10)

    # ==========================================
    # SLIDE 2: 4 大改變總覽對比表
    # ==========================================
    slide2 = prs.slides.add_slide(blank_layout)
    add_bg(slide2)

    # Page Header
    header_box = slide2.shapes.add_textbox(Inches(1.0), Inches(0.6), Inches(11.333), Inches(1.0))
    tf_h2 = header_box.text_frame
    p_h2 = tf_h2.paragraphs[0]
    p_h2.text = "Before vs After 核心改變總覽"
    p_h2.font.name = "PingFang TC"
    p_h2.font.size = Pt(28)
    p_h2.font.bold = True
    p_h2.font.color.rgb = COLOR_BNI_RED

    p_h2_sub = tf_h2.add_paragraph()
    p_h2_sub.text = "翻轉傳統商業模式，透過團隊合作創造無限效益"
    p_h2_sub.font.name = "PingFang TC"
    p_h2_sub.font.size = Pt(14)
    p_h2_sub.font.color.rgb = COLOR_MUTED_TEXT

    # Left Box: BEFORE Header Card
    before_hdr = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(1.7), Inches(5.0), Inches(0.6))
    before_hdr.fill.solid()
    before_hdr.fill.fore_color.rgb = COLOR_DARK_TEXT
    before_hdr.line.fill.background()
    p = before_hdr.text_frame.paragraphs[0]
    p.text = "BEFORE (過去痛點)"
    p.font.name = "PingFang TC"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE
    p.alignment = PP_ALIGN.CENTER

    # Right Box: AFTER Header Card
    after_hdr = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.133), Inches(1.7), Inches(5.0), Inches(0.6))
    after_hdr.fill.solid()
    after_hdr.fill.fore_color.rgb = COLOR_BNI_RED
    after_hdr.line.fill.background()
    p = after_hdr.text_frame.paragraphs[0]
    p.text = "AFTER (BNI 轉變價值)"
    p.font.name = "PingFang TC"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE
    p.alignment = PP_ALIGN.CENTER

    items = [
        ("單打獨鬥", "團隊合作"),
        ("產品服務單一", "創新整合"),
        ("人脈侷限", "長期有意義的關係"),
        ("資源有限", "跨界整合")
    ]

    start_y = 2.45
    card_h = 1.05
    gap_y = 0.15

    for idx, (b_text, a_text) in enumerate(items):
        curr_y = start_y + idx * (card_h + gap_y)

        # Before card
        b_card = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(curr_y), Inches(5.0), Inches(card_h))
        b_card.fill.solid()
        b_card.fill.fore_color.rgb = COLOR_BEFORE_BG
        b_card.line.color.rgb = COLOR_BEFORE_BORDER
        b_card.line.width = Pt(1)
        tf_b = b_card.text_frame
        tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
        p_b = tf_b.paragraphs[0]
        p_b.text = b_text
        p_b.font.name = "PingFang TC"
        p_b.font.size = Pt(20)
        p_b.font.bold = True
        p_b.font.color.rgb = COLOR_DARK_TEXT
        p_b.alignment = PP_ALIGN.CENTER

        # Arrow icon shape in between
        arrow = slide2.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(6.366), Inches(curr_y + 0.35), Inches(0.6), Inches(0.35))
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = COLOR_GOLD
        arrow.line.fill.background()

        # After card
        a_card = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.133), Inches(curr_y), Inches(5.0), Inches(card_h))
        a_card.fill.solid()
        a_card.fill.fore_color.rgb = COLOR_AFTER_BG
        a_card.line.color.rgb = COLOR_AFTER_BORDER
        a_card.line.width = Pt(1.5)
        tf_a = a_card.text_frame
        tf_a.vertical_anchor = MSO_ANCHOR.MIDDLE
        p_a = tf_a.paragraphs[0]
        p_a.text = a_text
        p_a.font.name = "PingFang TC"
        p_a.font.size = Pt(22)
        p_a.font.bold = True
        p_a.font.color.rgb = COLOR_BNI_RED
        p_a.alignment = PP_ALIGN.CENTER

    # ==========================================
    # SLIDE 3: 4 大維度深度解析頁
    # ==========================================
    slide3 = prs.slides.add_slide(blank_layout)
    add_bg(slide3)

    header_box3 = slide3.shapes.add_textbox(Inches(1.0), Inches(0.6), Inches(11.333), Inches(1.0))
    tf_h3 = header_box3.text_frame
    p_h3 = tf_h3.paragraphs[0]
    p_h3.text = "四 大 商業轉型維度解析"
    p_h3.font.name = "PingFang TC"
    p_h3.font.size = Pt(28)
    p_h3.font.bold = True
    p_h3.font.color.rgb = COLOR_BNI_RED

    p_h3_sub = tf_h3.add_paragraph()
    p_h3_sub.text = "從個體困境走向商業合作夥伴生態系"
    p_h3_sub.font.name = "PingFang TC"
    p_h3_sub.font.size = Pt(14)
    p_h3_sub.font.color.rgb = COLOR_MUTED_TEXT

    detail_cards = [
        {
            "num": "01",
            "title": "戰術模式轉型",
            "before": "單打獨鬥",
            "after": "團隊合作",
            "desc": "告別獨自面對市場競爭與承擔風險的孤立狀態，集結跨領域商業夥伴，發揮合作發揮槓桿效應。"
        },
        {
            "num": "02",
            "title": "服務範疇升級",
            "before": "產品服務單一",
            "after": "創新整合",
            "desc": "突破單一業務項目瓶頸，整合產業上下游優勢，打造一站式包套服務與創新商業模式。"
        },
        {
            "num": "03",
            "title": "人脈價值重構",
            "before": "人脈侷限",
            "after": "長期有意義的關係",
            "desc": "擺脫一次性或無效社交，在信任與誠信基礎上，建立可持續引薦與互利共榮的深度戰友鏈結。"
        },
        {
            "num": "04",
            "title": "資源範疇擴展",
            "before": "資源有限",
            "after": "跨界整合",
            "desc": "不再受限於個人資源與管道，透過 BNI 網絡實現跨產業資源對接，開啟全新商機與市場。"
        }
    ]

    card_positions = [
        (Inches(1.0), Inches(1.7)),
        (Inches(6.8), Inches(1.7)),
        (Inches(1.0), Inches(4.3)),
        (Inches(6.8), Inches(4.3))
    ]

    for idx, item in enumerate(detail_cards):
        x, y = card_positions[idx]
        w, h = Inches(5.533), Inches(2.35)

        card = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_WHITE
        card.line.color.rgb = COLOR_BNI_RED
        card.line.width = Pt(1.5)

        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_top = Inches(0.15)
        tf.margin_left = Inches(0.2)
        tf.margin_right = Inches(0.2)

        p1 = tf.paragraphs[0]
        p1.text = f"{item['num']}  {item['title']}"
        p1.font.name = "PingFang TC"
        p1.font.size = Pt(16)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_GOLD

        p2 = tf.add_paragraph()
        p2.text = f"{item['before']}  ➔  {item['after']}"
        p2.font.name = "PingFang TC"
        p2.font.size = Pt(18)
        p2.font.bold = True
        p2.font.color.rgb = COLOR_BNI_RED
        p2.space_before = Pt(4)

        p3 = tf.add_paragraph()
        p3.text = item['desc']
        p3.font.name = "PingFang TC"
        p3.font.size = Pt(13)
        p3.font.color.rgb = COLOR_DARK_TEXT
        p3.space_before = Pt(6)

    # ==========================================
    # SLIDE 4: 結語 / BNI 願景頁
    # ==========================================
    slide4 = prs.slides.add_slide(blank_layout)
    add_bg(slide4)

    card4 = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(1.8), Inches(10.333), Inches(4.3))
    card4.fill.solid()
    card4.fill.fore_color.rgb = COLOR_WHITE
    card4.line.color.rgb = COLOR_GOLD
    card4.line.width = Pt(2)

    tf4 = card4.text_frame
    tf4.word_wrap = True
    tf4.margin_top = Inches(0.4)
    tf4.margin_left = Inches(0.5)

    p4_1 = tf4.paragraphs[0]
    p4_1.text = "Givers Gain® 付出者收穫"
    p4_1.font.name = "PingFang TC"
    p4_1.font.size = Pt(20)
    p4_1.font.bold = True
    p4_1.font.color.rgb = COLOR_GOLD
    p4_1.alignment = PP_ALIGN.CENTER

    p4_2 = tf4.add_paragraph()
    p4_2.text = "擺脫單打獨鬥，與志同道合的夥伴共創無限價值"
    p4_2.font.name = "PingFang TC"
    p4_2.font.size = Pt(28)
    p4_2.font.bold = True
    p4_2.font.color.rgb = COLOR_BNI_RED
    p4_2.space_before = Pt(12)
    p4_2.alignment = PP_ALIGN.CENTER

    p4_3 = tf4.add_paragraph()
    p4_3.text = "通過建立「長期有意義的關係」，實現「創新整合」與「跨界合作」\n讓事業在強大的團隊支持下持續成長！"
    p4_3.font.name = "PingFang TC"
    p4_3.font.size = Pt(16)
    p4_3.font.color.rgb = COLOR_DARK_TEXT
    p4_3.space_before = Pt(16)
    p4_3.alignment = PP_ALIGN.CENTER

    prs.save(output_path)
    print(f"Successfully generated: {output_path}")

if __name__ == '__main__':
    out_file = "BNI_Before_After_Presentation.pptx"
    create_bni_presentation(out_file)
