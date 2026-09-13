import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def build_bni_presentation(output_path="BNI_Team_Presentation.pptx"):
    prs = Presentation()
    # 16:9 widescreen layout (13.333 x 7.5 inches)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # BNI Brand Color Palette
    BNI_RED = RGBColor(209, 32, 49)        # #d12031
    DARK_TEXT = RGBColor(26, 37, 48)       # #1a2530
    MUTED_TEXT = RGBColor(90, 110, 127)    # #5a6e7f
    GOLD_ACCENT = RGBColor(182, 123, 18)   # #b67b12
    GREEN_ACCENT = RGBColor(34, 139, 34)   # #228b22 (ESG Green)
    BLUE_ACCENT = RGBColor(30, 100, 180)   # Real Estate Blue
    BG_CARD = RGBColor(245, 247, 250)      # #f5f7fa
    BORDER_COLOR = RGBColor(218, 225, 233) # #dae1e9
    WHITE = RGBColor(255, 255, 255)

    FONT_MAIN = "Microsoft JhengHei"

    bg_img_path = "bnilogo.png"
    synergy_img_path = "synergy_diagram.jpg"

    def setup_slide_background(slide):
        if os.path.exists(bg_img_path):
            slide.shapes.add_picture(bg_img_path, 0, 0, width=prs.slide_width, height=prs.slide_height)

    def add_richman_presenter(slide, img_name, r_left, r_top, r_width):
        if os.path.exists(img_name):
            slide.shapes.add_picture(img_name, r_left, r_top, width=r_width)

    # ----------------------------------------------------
    # SLIDE 1: 空白頁 (封面開場 - Richman 誠摯歡迎姿態)
    # ----------------------------------------------------
    slide1 = prs.slides.add_slide(blank_layout)
    setup_slide_background(slide1)
    add_richman_presenter(slide1, "richman_s1.png", Inches(4.9), Inches(1.1), Inches(3.5))

    # ----------------------------------------------------
    # SLIDE 2: 自我介紹 (Richman 撫胸親切介紹)
    # ----------------------------------------------------
    slide2 = prs.slides.add_slide(blank_layout)
    setup_slide_background(slide2)
    add_richman_presenter(slide2, "richman_s2.png", Inches(9.6), Inches(1.8), Inches(3.2))

    title_box2 = slide2.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(8.5), Inches(1.2))
    tf2_title = title_box2.text_frame
    tf2_title.word_wrap = True
    p2 = tf2_title.paragraphs[0]
    p2.text = "自我介紹"
    p2.font.name = FONT_MAIN
    p2.font.size = Pt(36)
    p2.font.bold = True
    p2.font.color.rgb = BNI_RED

    p2_sub = tf2_title.add_paragraph()
    p2_sub.text = "ABOUT ME · 金融男神 Richman 專屬解說"
    p2_sub.font.name = FONT_MAIN
    p2_sub.font.size = Pt(16)
    p2_sub.font.color.rgb = MUTED_TEXT

    card2 = slide2.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.9), Inches(8.4), Inches(4.8)
    )
    card2.fill.solid()
    card2.fill.fore_color.rgb = BG_CARD
    card2.line.color.rgb = BORDER_COLOR
    card2.line.width = Pt(1.5)

    tf2 = card2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = Inches(0.4)
    tf2.margin_right = Inches(0.4)
    tf2.margin_top = Inches(0.4)
    tf2.margin_bottom = Inches(0.4)

    profile_items = [
        ("代表人物", "Richman（金融男神角色 IP 解說員）"),
        ("核心角色", "家族辦公室與跨界強強聯手 首席戰略顧問"),
        ("造型設定", "灰西裝、紫領帶、黑髮眼鏡，展現執行長級專業與信任感"),
        ("服務理念", "「整合三大專業團隊，提供企業與家族世代傳承的最強後盾。」"),
        ("核心優勢", "串聯「家族辦公室」、「建多室廣 ESG」、「問大師不動產」實現共創三贏。")
    ]

    for idx, (label, val) in enumerate(profile_items):
        if idx > 0:
            p_gap = tf2.add_paragraph()
            p_gap.space_before = Pt(12)
        else:
            p_gap = tf2.paragraphs[0]

        run_label = p_gap.add_run()
        run_label.text = f"●  {label}： "
        run_label.font.name = FONT_MAIN
        run_label.font.size = Pt(18)
        run_label.font.bold = True
        run_label.font.color.rgb = BNI_RED

        run_val = p_gap.add_run()
        run_val.text = val
        run_val.font.name = FONT_MAIN
        run_val.font.size = Pt(17)
        run_val.font.color.rgb = DARK_TEXT

    # ----------------------------------------------------
    # SLIDE 3: 為你介紹我的團隊 (Richman 手指向左側團隊簡報)
    # ----------------------------------------------------
    slide3 = prs.slides.add_slide(blank_layout)
    setup_slide_background(slide3)
    add_richman_presenter(slide3, "richman_s3.png", Inches(9.6), Inches(2.0), Inches(3.5))

    title_box3 = slide3.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(11.0), Inches(1.2))
    tf3 = title_box3.text_frame
    tf3.word_wrap = True
    p3 = tf3.paragraphs[0]
    p3.text = "為你介紹我的團隊"
    p3.font.name = FONT_MAIN
    p3.font.size = Pt(36)
    p3.font.bold = True
    p3.font.color.rgb = BNI_RED

    p3_sub = tf3.add_paragraph()
    p3_sub.text = "OUR TEAMS · 跨領域黃金陣容，全方位守護企業與資產"
    p3_sub.font.name = FONT_MAIN
    p3_sub.font.size = Pt(16)
    p3_sub.font.color.rgb = MUTED_TEXT

    team_overview_cards = [
        {
            "num": "01",
            "title": "家族辦公室",
            "tag": "財富傳承與稅務",
            "desc": "退休金規劃、安養信託、家族財富傳承，以及遺產稅與贈與稅佈局。",
            "color": BNI_RED
        },
        {
            "num": "02",
            "title": "建多室廣 ESG服務",
            "tag": "綠色永續改造",
            "desc": "老舊廠房辦公室改造、ESG綠色建材導入、ESG永續經營報告書輔導。",
            "color": GREEN_ACCENT
        },
        {
            "num": "03",
            "title": "問大師不動產生態圈",
            "tag": "資產活化與代管",
            "desc": "法拍屋投標買賣、室內裝修到包租代管、不動產稅務分析與傳承策略。",
            "color": BLUE_ACCENT
        }
    ]

    card_w3 = Inches(2.7)
    card_h3 = Inches(4.6)
    top_pos3 = Inches(2.0)
    spacing3 = Inches(0.25)

    for i, data in enumerate(team_overview_cards):
        left_pos3 = Inches(0.8) + i * (card_w3 + spacing3)

        c_shape = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos3, top_pos3, card_w3, card_h3)
        c_shape.fill.solid()
        c_shape.fill.fore_color.rgb = WHITE
        c_shape.line.color.rgb = data["color"]
        c_shape.line.width = Pt(2.0)

        ctf3 = c_shape.text_frame
        ctf3.word_wrap = True
        ctf3.margin_left = Inches(0.2)
        ctf3.margin_right = Inches(0.2)
        ctf3.margin_top = Inches(0.25)
        ctf3.margin_bottom = Inches(0.25)

        pn = ctf3.paragraphs[0]
        pn.text = data["num"]
        pn.font.name = FONT_MAIN
        pn.font.size = Pt(26)
        pn.font.bold = True
        pn.font.color.rgb = data["color"]

        pt = ctf3.add_paragraph()
        pt.space_before = Pt(6)
        pt.text = data["title"]
        pt.font.name = FONT_MAIN
        pt.font.size = Pt(18)
        pt.font.bold = True
        pt.font.color.rgb = DARK_TEXT

        ptag = ctf3.add_paragraph()
        ptag.space_before = Pt(4)
        ptag.text = f"【 {data['tag']} 】"
        ptag.font.name = FONT_MAIN
        ptag.font.size = Pt(13)
        ptag.font.bold = True
        ptag.font.color.rgb = data["color"]

        pd = ctf3.add_paragraph()
        pd.space_before = Pt(12)
        pd.text = data["desc"]
        pd.font.name = FONT_MAIN
        pd.font.size = Pt(14)
        pd.font.color.rgb = DARK_TEXT

    # ----------------------------------------------------
    # SLIDE 4: 第一個團隊：家族辦公室 (Richman 嚴謹手持公事包解說)
    # ----------------------------------------------------
    slide4 = prs.slides.add_slide(blank_layout)
    setup_slide_background(slide4)
    add_richman_presenter(slide4, "richman_s4.png", Inches(9.8), Inches(1.8), Inches(3.2))

    title_box4 = slide4.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(9.0), Inches(1.2))
    tf4 = title_box4.text_frame
    tf4.word_wrap = True
    p4 = tf4.paragraphs[0]
    p4.text = "第一個團隊：家族辦公室"
    p4.font.name = FONT_MAIN
    p4.font.size = Pt(34)
    p4.font.bold = True
    p4.font.color.rgb = BNI_RED

    p4_sub = tf4.add_paragraph()
    p4_sub.text = "TEAM 01 · 家族財富管理與稅務傳承服務"
    p4_sub.font.name = FONT_MAIN
    p4_sub.font.size = Pt(16)
    p4_sub.font.color.rgb = MUTED_TEXT

    services4 = [
        {
            "title": "1. 退休金規劃",
            "subtitle": "RETIREMENT PLANNING",
            "desc": "精確試算家族與個人理想退休需求，配置永續穩定的現金流方案。"
        },
        {
            "title": "2. 安養信託",
            "subtitle": "CARE TRUST SERVICES",
            "desc": "專款專用信託防護，確保高齡安養資金安全獨立，防範詐騙與非預期風險。"
        },
        {
            "title": "3. 財富傳承",
            "subtitle": "WEALTH SUCCESSION",
            "desc": "規劃家族資產平穩過渡與股權架構，傳承家族核心價值與永續財富。"
        },
        {
            "title": "4. 遺產稅和贈與稅的規劃",
            "subtitle": "ESTATE & GIFT TAX PLANNING",
            "desc": "合法合規預先節稅佈局，籌措稅源流動性，最大化完整保留家族財產。"
        }
    ]

    grid_w = Inches(4.3)
    grid_h = Inches(2.2)
    start_x = Inches(0.8)
    start_y = Inches(1.9)
    gap_x = Inches(0.3)
    gap_y = Inches(0.3)

    for i, s in enumerate(services4):
        row = i // 2
        col = i % 2
        lx = start_x + col * (grid_w + gap_x)
        ly = start_y + row * (grid_h + gap_y)

        s_shape = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, lx, ly, grid_w, grid_h)
        s_shape.fill.solid()
        s_shape.fill.fore_color.rgb = WHITE
        s_shape.line.color.rgb = BNI_RED
        s_shape.line.width = Pt(1.5)

        stf = s_shape.text_frame
        stf.word_wrap = True
        stf.margin_left = Inches(0.25)
        stf.margin_right = Inches(0.25)
        stf.margin_top = Inches(0.2)
        stf.margin_bottom = Inches(0.2)

        p_st = stf.paragraphs[0]
        p_st.text = s["title"]
        p_st.font.name = FONT_MAIN
        p_st.font.size = Pt(18)
        p_st.font.bold = True
        p_st.font.color.rgb = BNI_RED

        p_sub = stf.add_paragraph()
        p_sub.space_before = Pt(2)
        p_sub.text = s["subtitle"]
        p_sub.font.name = FONT_MAIN
        p_sub.font.size = Pt(10)
        p_sub.font.bold = True
        p_sub.font.color.rgb = GOLD_ACCENT

        p_sd = stf.add_paragraph()
        p_sd.space_before = Pt(6)
        p_sd.text = s["desc"]
        p_sd.font.name = FONT_MAIN
        p_sd.font.size = Pt(13)
        p_sd.font.color.rgb = DARK_TEXT

    # ----------------------------------------------------
    # SLIDE 5: 第二個團隊：建多室廣 ESG服務 (Richman 手持永續平板仰望解說)
    # ----------------------------------------------------
    slide5 = prs.slides.add_slide(blank_layout)
    setup_slide_background(slide5)
    add_richman_presenter(slide5, "richman_s5.png", Inches(9.8), Inches(1.5), Inches(3.2))

    title_box5 = slide5.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(9.0), Inches(1.2))
    tf5 = title_box5.text_frame
    tf5.word_wrap = True
    p5 = tf5.paragraphs[0]
    p5.text = "第二個團隊：建多室廣 ESG服務"
    p5.font.name = FONT_MAIN
    p5.font.size = Pt(34)
    p5.font.bold = True
    p5.font.color.rgb = GREEN_ACCENT

    p5_sub = tf5.add_paragraph()
    p5_sub.text = "TEAM 02 · 綠色建築改造與永續經營顧問"
    p5_sub.font.name = FONT_MAIN
    p5_sub.font.size = Pt(16)
    p5_sub.font.color.rgb = MUTED_TEXT

    services5 = [
        {
            "num": "01",
            "title": "老舊廠房或辦公室的改造",
            "subtitle": "FACILITY & OFFICE RENOVATION",
            "desc": "舊有空間活化轉型，全面提升空間能效、採光通風與企業空間新形象。"
        },
        {
            "num": "02",
            "title": "ESG 綠色建材導入",
            "subtitle": "GREEN BUILDING MATERIALS",
            "desc": "引進低碳環保綠建材，打造低節能減碳健康空間，符合國際綠建築標章。"
        },
        {
            "num": "03",
            "title": "ESG永續經營報告書",
            "subtitle": "SUSTAINABILITY REPORTING",
            "desc": "協助企業撰寫並發佈符合國際規範之 ESG 永續報告書，提升品牌綠色競爭力。"
        }
    ]

    card_w5 = Inches(8.8)
    card_h5 = Inches(1.35)
    start_y5 = Inches(2.0)
    gap_y5 = Inches(0.25)

    for i, s in enumerate(services5):
        ly5 = start_y5 + i * (card_h5 + gap_y5)
        s_shape5 = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), ly5, card_w5, card_h5)
        s_shape5.fill.solid()
        s_shape5.fill.fore_color.rgb = WHITE
        s_shape5.line.color.rgb = GREEN_ACCENT
        s_shape5.line.width = Pt(1.5)

        stf5 = s_shape5.text_frame
        stf5.word_wrap = True
        stf5.margin_left = Inches(0.3)
        stf5.margin_right = Inches(0.3)
        stf5.margin_top = Inches(0.15)
        stf5.margin_bottom = Inches(0.15)

        p_t5 = stf5.paragraphs[0]
        run_num = p_t5.add_run()
        run_num.text = f"[{s['num']}]  "
        run_num.font.name = FONT_MAIN
        run_num.font.size = Pt(18)
        run_num.font.bold = True
        run_num.font.color.rgb = GREEN_ACCENT

        run_title = p_t5.add_run()
        run_title.text = s["title"]
        run_title.font.name = FONT_MAIN
        run_title.font.size = Pt(18)
        run_title.font.bold = True
        run_title.font.color.rgb = DARK_TEXT

        p_d5 = stf5.add_paragraph()
        p_d5.space_before = Pt(4)
        p_d5.text = s["desc"]
        p_d5.font.name = FONT_MAIN
        p_d5.font.size = Pt(14)
        p_d5.font.color.rgb = MUTED_TEXT

    # ----------------------------------------------------
    # SLIDE 6: 第三個團隊：問大師不動產生態圈 (Richman 推眼鏡右側側臉專業分析)
    # ----------------------------------------------------
    slide6 = prs.slides.add_slide(blank_layout)
    setup_slide_background(slide6)
    add_richman_presenter(slide6, "richman_s6.png", Inches(9.6), Inches(1.8), Inches(3.3))

    title_box6 = slide6.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(9.0), Inches(1.2))
    tf6 = title_box6.text_frame
    tf6.word_wrap = True
    p6 = tf6.paragraphs[0]
    p6.text = "第三個團隊：問大師不動產生態圈"
    p6.font.name = FONT_MAIN
    p6.font.size = Pt(34)
    p6.font.bold = True
    p6.font.color.rgb = BLUE_ACCENT

    p6_sub = tf6.add_paragraph()
    p6_sub.text = "TEAM 03 · 全方位不動產投資、管理與傳承生態圈"
    p6_sub.font.name = FONT_MAIN
    p6_sub.font.size = Pt(16)
    p6_sub.font.color.rgb = MUTED_TEXT

    services6 = [
        {
            "title": "法拍屋投標與買賣",
            "tag": "投資精準進場",
            "desc": "專業法拍市場分析、法拍屋產權調查、代標投標與買賣交易服務。"
        },
        {
            "title": "室內裝修到包租代管",
            "tag": "資產增值代管",
            "desc": "一條龍裝修規劃設計、高品質房屋修繕，以及後續專業租務管理與包租代管。"
        },
        {
            "title": "不動產稅務分析及傳承策略",
            "tag": "稅務傳承佈局",
            "desc": "精算房地合一稅與各類稅負，規劃最佳不動產持有結構與世代傳承策略。"
        }
    ]

    card_w6 = Inches(8.8)
    card_h6 = Inches(1.35)
    start_y6 = Inches(2.0)
    gap_y6 = Inches(0.25)

    for i, s in enumerate(services6):
        ly6 = start_y6 + i * (card_h6 + gap_y6)
        s_shape6 = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), ly6, card_w6, card_h6)
        s_shape6.fill.solid()
        s_shape6.fill.fore_color.rgb = WHITE
        s_shape6.line.color.rgb = BLUE_ACCENT
        s_shape6.line.width = Pt(1.5)

        stf6 = s_shape6.text_frame
        stf6.word_wrap = True
        stf6.margin_left = Inches(0.3)
        stf6.margin_right = Inches(0.3)
        stf6.margin_top = Inches(0.15)
        stf6.margin_bottom = Inches(0.15)

        p_t6 = stf6.paragraphs[0]
        run_tag = p_t6.add_run()
        run_tag.text = f"【 {s['tag']} 】 "
        run_tag.font.name = FONT_MAIN
        run_tag.font.size = Pt(16)
        run_tag.font.bold = True
        run_tag.font.color.rgb = BLUE_ACCENT

        run_title = p_t6.add_run()
        run_title.text = s["title"]
        run_title.font.name = FONT_MAIN
        run_title.font.size = Pt(18)
        run_title.font.bold = True
        run_title.font.color.rgb = DARK_TEXT

        p_d6 = stf6.add_paragraph()
        p_d6.space_before = Pt(4)
        p_d6.text = s["desc"]
        p_d6.font.name = FONT_MAIN
        p_d6.font.size = Pt(14)
        p_d6.font.color.rgb = MUTED_TEXT

    # ----------------------------------------------------
    # SLIDE 7: 強強聯手，共創三贏 (Richman 舉雙手歡慶三贏綜效)
    # ----------------------------------------------------
    slide7 = prs.slides.add_slide(blank_layout)
    setup_slide_background(slide7)
    add_richman_presenter(slide7, "richman_s7.png", Inches(10.2), Inches(3.4), Inches(2.9))

    title_box7 = slide7.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.0), Inches(1.1))
    tf7 = title_box7.text_frame
    tf7.word_wrap = True
    p7 = tf7.paragraphs[0]
    p7.text = "強強聯手，共創三贏"
    p7.font.name = FONT_MAIN
    p7.font.size = Pt(36)
    p7.font.bold = True
    p7.font.color.rgb = BNI_RED

    p7_sub = tf7.add_paragraph()
    p7_sub.text = "STRATEGIC WIN-WIN-WIN ALLIANCE · 三大生態圈跨界整合與綜效"
    p7_sub.font.name = FONT_MAIN
    p7_sub.font.size = Pt(15)
    p7_sub.font.color.rgb = MUTED_TEXT

    # Diagram Image Box
    if os.path.exists(synergy_img_path):
        slide7.shapes.add_picture(synergy_img_path, Inches(0.8), Inches(1.8), width=Inches(9.2))

    # Bottom Summary Box
    summary_shape = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.7), Inches(9.2), Inches(1.2))
    summary_shape.fill.solid()
    summary_shape.fill.fore_color.rgb = BG_CARD
    summary_shape.line.color.rgb = BNI_RED
    summary_shape.line.width = Pt(1.5)

    stf7 = summary_shape.text_frame
    stf7.word_wrap = True
    stf7.margin_left = Inches(0.3)
    stf7.margin_right = Inches(0.3)
    stf7.margin_top = Inches(0.15)
    stf7.margin_bottom = Inches(0.15)

    p_sum = stf7.paragraphs[0]
    p_sum.text = "💡 綜效優勢：三大團隊資源無縫對接"
    p_sum.font.name = FONT_MAIN
    p_sum.font.size = Pt(16)
    p_sum.font.bold = True
    p_sum.font.color.rgb = BNI_RED

    p_sum_d = stf7.add_paragraph()
    p_sum_d.space_before = Pt(3)
    p_sum_d.text = "結合「家族辦公室」傳承節稅規劃 +「建多室廣」綠色永續改造 +「問大師」不動產生態圈，實現客戶資產最大化與永續經營雙贏目標！"
    p_sum_d.font.name = FONT_MAIN
    p_sum_d.font.size = Pt(13)
    p_sum_d.font.color.rgb = DARK_TEXT

    prs.save(output_path)
    print(f"Successfully saved 7-slide PPTX with 7 unique Richman presenters at: {output_path}")

if __name__ == "__main__":
    build_bni_presentation()
