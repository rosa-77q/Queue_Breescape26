import os
import ssl
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import urllib.parse
import urllib.request
import base64

# --- 0. 環境修復與 Favicon 設置 ---
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

# 配置設定
ACCESS_PASSWORD = "breescape2026" # 更新後的密碼
SHEET_ID = "1ILGAE7VSm01qsQufx8Fk2hsdt3ltUJmfhyDNa4yO8b0"

FAVICON_FILE = "QueueFava.png"
p_icon = FAVICON_FILE if os.path.exists(FAVICON_FILE) else "📊"

st.set_page_config(page_title="Breescape | 2026 Strategy Portal", layout="wide", page_icon=p_icon)

# --- 1. 全域視覺樣式 (CSS) ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Lato:wght@300;400;700&family=Oswald:wght@600;700&display=swap');
[data-testid="stAppViewBlockContainer"] { padding-top: 1.5rem !important; }
html, body, [class*="css"] { font-family: 'Lato', sans-serif; }
h1, h2, h3, .client-title, [data-testid="stMetricLabel"] p {
    font-family: 'Oswald', sans-serif !important;
    text-transform: uppercase;
    letter-spacing: 1px;
}
.custom-header { display: flex; align-items: center; gap: 15px; margin-bottom: 25px; border-bottom: 2px solid #000; padding-bottom: 15px; }
.custom-header img { width: 180px; height: auto; }
.custom-header h2 { margin: 0 !important; font-size: 24px; line-height: 1.2; font-weight: 700; }
.overview-card { background-color: #F8F9FA; padding: 20px; border: 1px solid #EEEEEE; height: 100%; border-radius: 2px; }
.strategy-card { background-color: #FFFFFF; padding: 25px; border: 1px solid #F0F0F0; border-top: 4px solid #000; box-shadow: 0 4px 6px rgba(0,0,0,0.02); }
.brief-btn { display: inline-block; background-color: #000000; color: #FFFFFF !important; padding: 10px 20px; text-decoration: none; font-family: 'Oswald'; font-size: 13px; margin-top: 15px; }
.stButton>button { background-color: #FFFFFF !important; color: #000000 !important; font-family: 'Oswald' !important; font-weight: 700 !important; border-radius: 0px !important; width: 100% !important; border: 1px solid #000 !important; }
.insight-card { background-color: #000; color: #FFF; padding: 20px; border-left: 6px solid #888; margin-bottom: 20px; }

/* 右下角圖片水印 */
.logo-watermark {
    position: fixed;
    bottom: 30px;
    right: 30px;
    width: 100px;
    opacity: 0.12;
    z-index: 9999;
    pointer-events: none;
}
</style>
""", unsafe_allow_html=True)

# --- 2. 登錄邏輯 ---
def check_password():
    if st.session_state.get("password_correct", False): return True
    st.markdown("<style>.stApp { background-color: #000000 !important; }</style>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([0.15, 1, 3])
    with c2:
        st.write("<br><br><br>", unsafe_allow_html=True)
        if os.path.exists("Queue Logo.png"): st.image("Queue Logo.png", width=160)
        st.markdown("<p style='color:white; font-family:Oswald; font-size:12px;'>CLIENT ACCESS PORTAL</p>", unsafe_allow_html=True)
        pwd = st.text_input("PASSWORD", type="password", label_visibility="collapsed")
        if st.button("ENTER"):
            if pwd == ACCESS_PASSWORD:
                st.session_state["password_correct"] = True
                st.rerun()
            else: st.error("ACCESS DENIED")
    return False

if check_password():
   # --- 3. 側邊欄 ---
    with st.sidebar:
        # 1. Logo
        logo_path = "Queue Logo-01 transp.png"
        if os.path.exists(logo_path):
            st.image(logo_path, use_container_width=True)
        else:
            st.markdown("<h2 style='font-family:Oswald; font-weight:700;'>QUEUE</h2>", unsafe_allow_html=True)
        
        st.divider()
        import datetime
        current_date = datetime.date.today().strftime("%B %d, %Y")

        # 这里的样式定义不使用 f-string，避免花括号冲突
        style_html = """
        <style>
            .meta-label { font-family: 'Oswald'; font-size: 11px; color: #888; letter-spacing: 1px; margin-bottom: 4px; }
            .meta-content { font-family: 'Helvetica Neue'; font-weight: 700; font-size: 15px; color: #000; margin-bottom: 20px; }
            .agency-name { font-family: 'Oswald'; font-weight: 700; font-size: 18px; color: #000; margin-bottom: 20px; }
        </style>
        """
        st.markdown(style_html, unsafe_allow_html=True)

        # 纯内容渲染
        st.markdown('<p class="meta-label">PRESENTED BY</p>', unsafe_allow_html=True)
        st.markdown('<p class="agency-name">QUEUE AGENCY</p>', unsafe_allow_html=True)
        
        st.markdown('<p class="meta-label">REPORT DATE</p>', unsafe_allow_html=True)
        st.markdown(f'<p class="meta-content">{current_date}</p>', unsafe_allow_html=True) # 这里只在这一行用 f-string
        
        st.markdown('<p class="meta-label">VERSION</p>', unsafe_allow_html=True)
        st.markdown('<p class="meta-content">V1.0 / PROPOSAL</p>', unsafe_allow_html=True)
        
        st.divider()

       # 3. 按钮区
        st.markdown('<p class="meta-label">INQUIRIES</p>', unsafe_allow_html=True)
        # 联系按钮 (黑底)
        st.link_button("CONTACT US", "mailto:info@queue-agency.com", use_container_width=True)
        
        # 底部退出按钮 (更细微)
        st.write("<br>" * 6, unsafe_allow_html=True) 
        if st.button("LOGOUT / 退出系统", use_container_width=True):
            st.session_state["password_correct"] = False
            st.rerun()
           
    # --- 4. 主頁面內容 ---
    # Header: Breescape Logo + Title
    st.markdown(f'<div class="custom-header"><img src="https://assets.wfcdn.com/im/80292537/resize-h600-w600%5Ecompr-r85/3436/343688156/Breescape.jpg"><h2>Vendor Support Proposal</h2></div>', unsafe_allow_html=True)

    # 核心戰略定位
    st.markdown("""
    <div class="insight-card">
        <p style="font-family: 'Oswald'; font-size: 12px; color: #AAA; margin-bottom:5px;">STRATEGIC CORE</p>
        <h2 style="margin:0; color:white;">ENHANCED PRESENCE</h2>
        <p style="font-size: 15px; color: #DDD; margin-top:10px;">通过多维度的出现方式，持续增加品牌的真实存在与自然曝光。
</p>
    </div>
    """, unsafe_allow_html=True)

    # 分類展示 Tab
    t1, t2, t3, t4 = st.tabs(["Proposed Concepts", "Operational Timeline", "Service Framework", "Past Cases Gallery"])

    with t1:
        st.write("<br>", unsafe_allow_html=True)
        # 完全對齊 T3 的灰色卡片風格
        st.markdown("""
        <style>
            .overview-card-grey {
                background-color: #F9F9F9; 
                padding: 14px;
                border: none;
                border-radius: 4px;
                color: #000;
                margin-bottom: 14px;
                min-height: 420px;
            }
            .label-grey {
                font-family: 'Oswald', sans-serif;
                color: #888;
                font-size: 14px;
                letter-spacing: 2px;
                text-transform: uppercase;
                margin: 0;
            }
            .title-black {
                font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
                color: #000;
                font-size: 16px;!important */
                font-weight: 700; /* 極致黑體 */
                line-height: 1.1;
                margin-top: 8px;
                margin-bottom: 0;
                text-transform: uppercase;
            }
            .hr-thin {
                border: 0;
                border-top: 1px solid #DDD;
                margin: 12x 0;
            }
            .body-text {
                font-size: 14px;
                color: #333;
                line-height: 1.7;
            }
            .body-text b {
                color: #000;
                font-weight: 700;
            }
        </style>
        """, unsafe_allow_html=True)

        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown("""
            <div class="overview-card-grey">
                <p class="label-grey">TRACK 01</p>
                <h2 class="title-black">PARTERNSHIP<br>SUPPORT</h2>
                <hr class="hr-thin">
                <div class="body-text">
                <b>全年度资源置入与精准渗透</b><br><br>
                这一合作方向以 线下活动参与与长期 Seeding 为核心，重点在于让 Breescape 在合适的生活方式与文化场景中 持续出现。我们协助品牌判断哪些活动与场合值得参与，并通过长期、精选的 Seeding，让产品自然地进入真实使用环境中。这一过程中产生的内容，多为被动、自然形成的素材——来自真实使用、活动现场与社交平台上的自然分享；在有明确需求时，也可根据品牌目标进行有计划的策划与内容抓取。<br><br>
                <b>执行亮点:</b><br>
               <ul style="padding-left: 18px; margin-top: 5px;">
                        <li><b>持续、稳定的品牌出现</b><br>在一年中反复出现在合适的场景里，形成连续而非一次性的品牌曝光。</li>
                        <li style="margin-top: 10px;"><b>真实、自然的内容累积</b><br>以自然产生的素材为主，并在有明确需求时，补充计划性内容支持。</li>
                        <li style="margin-top: 10px;"><b>降低内容制作压力</b><br>通过活动与 Seeding 的自然产出，减少品牌 in-house 团队对高频内容拍摄的依赖。</li>
                    </ul>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
        with c2:
            st.markdown("""
            <div class="overview-card-grey">
                <p class="label-grey">TRACK 02</p>
                <h2 class="title-black">AMBASSADOR<br>RADIATION</h2>
                <hr class="hr-thin">
                <div class="body-text">
                <b>大使价值延伸与圈层影响</b><br><br>
                这一合作方向围绕 Ashley Graham 作为品牌大使的长期价值延展，重点不在于单次、明确的商业广告曝光，而在于通过更自然、更偏私域的方式，让品牌进入与她高度相关、且具信任基础的核心圈层。我们可协助品牌在合适的时机，通过 特别系列（collection）礼品、或 支持品牌大使的私密聚会及小型互动场合，让品牌在不增加明显“广告感”的前提下，被自然感知、记录与分享。<br><br>
                <b>执行亮点:</b><br>
                    <ul style="padding-left: 18px; margin-top: 5px;">
                        <li><b>延展大使合作的长期回报</b><br>不局限于单次 campaign，让代言价值在更多真实场景中持续发挥作用。</li>
                        <li style="margin-top: 10px;"><b>获取更自然的社交内容与曝光</b><br>内容多来自真实社交与互动环境，整体更轻、更不具商业感。</li>
                        <li style="margin-top: 10px;"><b>触达更高信任度的核心人群</b><br>通过大使的个人与职业圈层，建立更具信任基础的品牌感知。</li>
                    </ul>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
        with c3:
            st.markdown("""
            <div class="overview-card-grey">
                <p class="label-grey">TRACK 03</p>
                <h2 class="title-black">SPECIAL<br>EVENTS</h2>
                <hr class="hr-thin">
                <div class="body-text">
                <b>关键文化节点对接与线下执行支持</b><br><br>
                这一合作方向聚焦于 关键文化节点与线下活动的参与与落地，例如 Coachella、NYFW 等阶段性时间节点或相关文化场合，重点在于为 Breescape 寻找真正适合品牌出现的时机与场景。我们可助品牌对接已有的文化活动或合作机会，也可在合适的前提下，围绕这些节点协助策划品牌主导的线下场景，将产品体验自然融入现场环境中，而非作为突兀的展示或露出。<br><br>
                <b>执行亮点:</b><br>
                    <ul style="padding-left: 18px; margin-top: 5px;">
                        <li><b>在明确时间节点集中出现</b><br>围绕如 Coachella、NYFW 等关键时间点参与或落地线下场景，提升出现的集中度与记忆度。</li>
                        <li style="margin-top: 10px;"><b>获取高质量的现场内容素材</b><br>来自真实场景与自然互动的影像内容，更具长期使用价值。</li>
                        <li style="margin-top: 10px;"><b>灵活、可控的执行方式</b><br>可根据节点属性与实际需求，提供策划、执行或轻量支持，避免过度投入。</li>
                    </ul>
                </div>
            </div>
            """, unsafe_allow_html=True)
    with t2:
        st.write("<br>", unsafe_allow_html=True)
        
        # 定义样式变量
        t2_card = "background-color: #F9F9F9; padding: 20px; border-radius: 4px; margin-bottom: 20px;"
        t2_label = "font-family: 'Oswald', sans-serif; color: #888; font-size: 13px; letter-spacing: 2px; text-transform: uppercase;"
        t2_title = "font-family: 'Helvetica Neue', Arial, sans-serif; color: #000; font-size: 20px; font-weight: 900; line-height: 1.2; margin-top: 10px;"
        t2_body = "font-size: 14px; color: #333; line-height: 1.7;"

        st.markdown("### STRATEGIC MILESTONES")
        st.markdown("""
        <p style="font-size: 14px; color: #666; margin-bottom: 25px;">
        <b>建议节奏参考</b>（更符合凉感季节性｜非固定规划）<br>
        基于凉感产品的销售季节性（春末夏初即进入主窗口），以下为一个仅供参考的推进节奏。具体节奏与重点可根据品牌内部计划灵活调整。
        </p>
        """, unsafe_allow_html=True)

        # Phase 01
        st.markdown(f"""
        <div style="{t2_card}">
            <p style="{t2_label}">PHASE 01: 预热与准备（约 1–2 月）</p>
            <h2 style="{t2_title}">先把“能用的内容”准备起来</h2>
            <hr style="border: 0; border-top: 1px solid #DDD; margin: 15px 0;">
            <div style="{t2_body}">
                <ul style="padding-left: 18px;">
                    <li><b>轻量启动</b>：积累基础视觉与核心卖点表达素材。</li>
                    <li><b>小范围精选 Seeding</b>：优先拿到真实体验反馈与早期内容。</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Phase 02
        st.markdown(f"""
        <div style="{t2_card}">
            <p style="{t2_label}">PHASE 02: 早季启动（约 3–4 月）</p>
            <h2 style="{t2_title}">开始更明确地“出现”，让市场先看到</h2>
            <hr style="border: 0; border-top: 1px solid #DDD; margin: 15px 0;">
            <div style="{t2_body}">
                <ul style="padding-left: 18px;">
                    <li>扩大到更贴近季节的场景（室内/户外、旅行、日常恢复等）。</li>
                    <li>视条件推进大使相关的自然联动（不追求硬广感）。</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Phase 03
        st.markdown(f"""
        <div style="{t2_card}">
            <p style="{t2_label}">PHASE 03: 旺季主窗口（约 5–7 月）</p>
            <h2 style="{t2_title}">把前期积累用起来，支持销售与投放需求</h2>
            <hr style="border: 0; border-top: 1px solid #DDD; margin: 15px 0;">
            <div style="{t2_body}">
                <ul style="padding-left: 18px;">
                    <li>将前期自然产生 + 计划性抓取的内容，按需投入重点渠道/投放。</li>
                    <li>以“<b>可复用内容资产</b>”为核心，减少临时高频拍摄压力。</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Phase 04
        st.markdown(f"""
        <div style="{t2_card}">
            <p style="{t2_label}">PHASE 04: 盛夏后段（约 8 月及以后）</p>
            <h2 style="{t2_title}">做复盘与延展，为下一季留资产</h2>
            <hr style="border: 0; border-top: 1px solid #DDD; margin: 15px 0;">
            <div style="{t2_body}">
                <ul style="padding-left: 18px;">
                    <li>归档与整理全年度可用素材、口碑点与高效场景。</li>
                    <li>为来年更早启动预留内容与节奏基础。</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <p style="font-size: 12px; color: #999; font-style: italic; margin-top: 10px;">
        注：以上为建议性节奏，用于帮助品牌更从容地安排出现与内容积累，并非固定执行计划。
        </p>
        """, unsafe_allow_html=True)
    with t3:
        st.write("<br>", unsafe_allow_html=True)
        
        # 定义 T3 专用样式变量
        t3_card = "background-color: #F9F9F9; padding: 20px; border-radius: 4px; margin-bottom: 20px;"
        t3_label = "font-family: 'Oswald', sans-serif; color: #888; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; margin: 0;"
        t3_price = "font-family: 'Arial Black', sans-serif; color: #000; font-size: 28px; font-weight: 900; line-height: 1; margin-top: 10px;"
        t3_title = "font-family: 'Helvetica Neue', Arial, sans-serif; color: #000; font-size: 22px; font-weight: 900; margin-bottom: 15px;"
        t3_body = "font-size: 14px; color: #333; line-height: 1.7;"

        # --- Section 01: Monthly Retainer ---
        st.markdown(f"""
        <div style="{t3_card}">
            <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                <div style="flex: 1;">
                    <p style="{t3_label}">FEE STRUCTURE 01</p>
                    <h2 style="{t3_title}">Monthly Retainer<br>(Starting)</h2>
                    <div style="{t3_price}">$7,000 <span style="font-size:16px; font-weight:normal;">/ month</span></div>
                </div>
                <div style="flex: 1.5; border-left: 1px solid #DDD; padding-left: 40px;">
                    <p style="{t3_body}">
                        月度 retainer 主要用于支持长期、持续的合作推进，涵盖日常的对外协作、关系维护与执行管理。
                    </p>
                    <div style="{t3_body}; margin-top: 20px;">
                        <b style="color:#000;">视客户需求而定，本案可能包括：</b>
                        <ul style="padding-left: 18px; margin-top: 10px;">
                            <li><b>Partnership Outreach & Management</b><br>对外合作与资源沟通的日常推进与管理，包括潜在合作机会的跟进、协调与对接。</li>
                            <li style="margin-top: 15px;"><b>Ongoing Seeding Execution</b><br>常规 seeding 的执行与统筹，包括名单整理、寄送安排、沟通跟进与内容回收。</li>
                        </ul>
                        <p style="font-size: 12px; color: #999; margin-top: 20px; font-style: italic;">
                            * 具体的工作重点会根据每个月的实际情况与品牌需求进行调整。
                        </p>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # --- Section 02: Special Events ---
        st.markdown(f"""
        <div style="{t3_card}">
            <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                <div style="flex: 1;">
                    <p style="{t3_label}">FEE STRUCTURE 02</p>
                    <h2 style="{t3_title}">Special Events</h2>
                    <div style="{t3_price}">Project-based</div>
                </div>
                <div style="flex: 1.5; border-left: 1px solid #DDD; padding-left: 40px;">
                    <p style="{t3_body}">
                        涉及到较为集中的线下活动或重点节点时，将以项目形式单独推进，不包含在月度 retainer 内。
                    </p>
                    <div style="{t3_body}; margin-top: 25px;">
                        <div style="background-color: #000; color: #FFF; padding: 12px 20px; border-radius: 2px; display: inline-block; font-weight: 800;">
                            Project Management Fee：20%
                        </div>
                        <p style="margin-top: 15px;">
                            适用于 Special Events 类活动，主要覆盖整体策划统筹、第三方供应商管理及现场执行支持。
                        </p>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with t4:
        st.write("<br>", unsafe_allow_html=True)
        
        # 1. Gallery 专属 CSS 样式
        st.markdown("""
            <style>
                /* 箭头按钮样式：去边框、透明背景、大字号 */
                div[data-testid="column"] .stButton button {
                    background-color: transparent !important;
                    border: none !important;
                    color: #BBB !important; 
                    font-size: 28px !important;
                    font-weight: 100 !important;
                    padding: 0 !important;
                    line-height: 1 !important;
                    transition: 0.3s ease;
                }
                div[data-testid="column"] .stButton button:hover {
                    color: #000 !important;
                    background-color: transparent !important;
                    transform: translateX(2px);
                }
                div[data-testid="column"] .stButton button:active {
                    background-color: transparent !important;
                }
                /* 强制图片容器维持 4:3 比例 */
                .img-container-43 {
                    width: 100%;
                    padding-top: 75%; /* 4:3 Aspect Ratio (3 / 4 = 0.75) */
                    position: relative;
                    overflow: hidden;
                    border-radius: 2px;
                }
                .img-container-43 img {
                    position: absolute;
                    top: 0;
                    left: 0;
                    width: 100%;
                    height: 100%;
                    object-fit: cover;
                }
            </style>
        """, unsafe_allow_html=True)

        # 2. 数据准备 (更新了 Case 1 的 7 张图)
        case_data = {
            "case1": [
                {"url": "https://d2qm30jidfbm96.cloudfront.net/uploads/bfa/51130/7380639/wl_51130_7380639.jpg", "label": "01"},
                {"url": "https://d2qm30jidfbm96.cloudfront.net/uploads/bfa/51130/7379422/wl_51130_7379422.jpg", "label": "02"},
                {"url": "https://d2qm30jidfbm96.cloudfront.net/uploads/bfa/51130/7379485/wl_51130_7379485.jpg", "label": "03"},
                {"url": "https://d2qm30jidfbm96.cloudfront.net/uploads/bfa/51130/7379416/wl_51130_7379416.jpg", "label": "04"},
                {"url": "https://d2qm30jidfbm96.cloudfront.net/uploads/bfa/51130/7379450/wl_51130_7379450.jpg", "label": "05"},
                {"url": "https://d2qm30jidfbm96.cloudfront.net/uploads/bfa/51130/7379431/wl_51130_7379431.jpg", "label": "06"},
                {"url": "https://d2qm30jidfbm96.cloudfront.net/uploads/bfa/51130/7379487/wl_51130_7379487.jpg", "label": "07"}
            ],
            "case2": [
                {"url": "https://i.ibb.co/7PMf5nF/Event-25.jpg", "label": "01"},
                {"url": "https://i.ibb.co/v6DMTLS1/Event-4.jpg", "label": "02"},
                {"url": "https://i.ibb.co/PG7vy3BL/Event-15.jpg", "label": "03"}
            ],
            "case3": [
                {"url": "https://i.ibb.co/gMKhpF43/boulgates-insta360-launch-grandcentral-nyc-select-1001778.jpg", "label": "01"},
                {"url": "https://i.ibb.co/wrRZn6Hh/boulgates-insta360-launch-grandcentral-nyc-09612.jpg", "label": "02"},
                {"url": "https://i.ibb.co/ks4zdQct/boulgates-insta360-launch-grandcentral-nyc-08912.jpg", "label": "03"},
                {"url": "https://i.ibb.co/MDhsS03f/boulgates-insta360-launch-grandcentral-nyc-027.jpg", "label": "04"}
            ],
            "case4": [
                {"url": "https://i.ibb.co/7fkxjJM/0a3559024af9223c3add417e379e5040.jpg", "label": "01"},
                {"url": "https://i.ibb.co/CsXR7LYm/09d51651367324b3a8144f934403b2c1.jpg", "label": "02"}
            ]
        }

        # 3. 初始化索引
        for key in case_data.keys():
            if f"idx_{key}" not in st.session_state:
                st.session_state[f"idx_{key}"] = 0

        # 4. 渲染函数
        def render_case_slide(column, case_id, title):
            with column:
                current_idx = st.session_state[f"idx_{case_id}"]
                img_list = case_data[case_id]
                
                # 4:3 比例的色块卡片
                st.markdown(f"""
                <div style="background-color: #F9F9F9; padding: 22px; border-radius: 4px; margin-bottom: 5px;">
                    <div style="font-family: 'Helvetica Neue', sans-serif; font-weight: 900; color: #000; font-size: 16px; margin-bottom: 15px; letter-spacing: 1px;">{title}</div>
                    <div class="img-container-43">
                        <img src="{img_list[current_idx]['url']}">
                    </div>
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 12px;">
                        <p style="font-family:Oswald; font-size:10px; color:#BBB; letter-spacing:1px; margin:0;">{img_list[current_idx]['label']}</p>
                        <p style="font-family:Oswald; font-size:10px; color:#DDD; margin:0;">{current_idx + 1} / {len(img_list)}</p>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                # 箭头交互区 [1, 1, 8]
                arr_c1, arr_c2, arr_space = st.columns([1, 1, 8])
                with arr_c1:
                    if st.button("←", key=f"p_{case_id}"):
                        st.session_state[f"idx_{case_id}"] = (current_idx - 1) % len(img_list)
                        st.rerun()
                with arr_c2:
                    if st.button("→", key=f"n_{case_id}"):
                        st.session_state[f"idx_{case_id}"] = (current_idx + 1) % len(img_list)
                        st.rerun()
                
                st.write("<div style='margin-bottom:30px;'></div>", unsafe_allow_html=True)

        # 5. 执行 2x2 矩阵排列
        r1_c1, r1_c2 = st.columns(2)
        r2_c1, r2_c2 = st.columns(2)
        
        render_case_slide(r1_c1, "case1", "01 / Wisdom + MANIC Agency NYFW Afterparty ")
        render_case_slide(r1_c2, "case2", "02 / KUNHONG NYFW")
        render_case_slide(r2_c1, "case3", "03 / INSTA 360 X5 NYC Launch")
        render_case_slide(r2_c2, "case4", "04 / Tension Archive NYFW")

    # --- 5. 水印與腳註 ---
if os.path.exists("Queue Logo-01 transp.png"):
        with open("Queue Logo-01 transp.png", "rb") as f:
            enc = base64.b64encode(f.read()).decode()
            st.markdown(f'<img src="data:image/png;base64,{enc}" class="logo-watermark">', unsafe_allow_html=True)