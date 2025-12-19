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
    # --- 3. 側邊欄 (與你原本功能一致) ---
    with st.sidebar:
        if os.path.exists("Queue Logo-01 transp.png"):
            st.image("Queue Logo-01 transp.png", use_container_width=True)
        st.divider()
        st.markdown("<p style='font-family:Oswald; font-size:11px; color:#888;'>PRESENTED BY</p><p style='font-family:Oswald; font-weight:700; font-size:18px;'>QUEUE AGENCY</p>", unsafe_allow_html=True)
        st.write("<br>", unsafe_allow_html=True)
        if st.button("LOGOUT"):
            st.session_state["password_correct"] = False
            st.rerun()

    # --- 4. 主頁面內容 ---
    # Header: Breescape Logo + Title
    st.markdown(f'<div class="custom-header"><img src="https://assets.wfcdn.com/im/80292537/resize-h600-w600%5Ecompr-r85/3436/343688156/Breescape.jpg"><h2>2026 BRAND EVOLUTION STRATEGY</h2></div>', unsafe_allow_html=True)

    # 核心戰略定位
    st.markdown("""
    <div class="insight-card">
        <p style="font-family: 'Oswald'; font-size: 12px; color: #AAA; margin-bottom:5px;">STRATEGIC CORE</p>
        <h2 style="margin:0; color:white;">THE RECOVERY SANCTUARY</h2>
        <p style="font-size: 15px; color: #DDD; margin-top:10px;">將 Breescape 從科技單品升華為「高效能修復」的生活方式。結合 Ashley 的名流資源，鎖定 2026 核心增長目標。</p>
    </div>
    """, unsafe_allow_html=True)

    # 分類展示 Tab
    t1, t2, t3, t4 = st.tabs(["CREATIVE PILLARS", "CALENDAR & TIMELINE", "INVESTMENT STRUCTURE", "PAST CASE STUDIES"])

    with t1:
        st.write("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown('<div class="strategy-card">', unsafe_allow_html=True)
            st.markdown('<p style="font-family:Oswald; color:#888;">01. SEEDING</p><h3>ASHLEY & FRIENDS</h3>', unsafe_allow_html=True)
            st.write("利用 Ashley 的社交槓桿，針對 VIP 名人與頭部網紅進行精準發品。加入聯名卡片與禮物，大幅提升開箱分享率。")
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="strategy-card">', unsafe_allow_html=True)
            st.markdown('<p style="font-family:Oswald; color:#888;">02. EVENT</p><h3>URBAN OASIS (NYFW)</h3>', unsafe_allow_html=True)
            st.write("在紐約時裝周期間舉辦私密修復晚宴（Private Dinner），將品牌色融入裝置藝術，為媒體與名流提供極致舒適的靜謐空間。")
            st.markdown('</div>', unsafe_allow_html=True)

        with col3:
            st.markdown('<div class="strategy-card">', unsafe_allow_html=True)
            st.markdown('<p style="font-family:Oswald; color:#888;">03. ACTIVATION</p><h3>DESERT COOLING (COACHELLA)</h3>', unsafe_allow_html=True)
            st.write("針對音樂節高溫場景，打造 Breescape 涼感體驗站。產出大量具備『功能實測感』的 Lifestyle 內容，備戰夏季銷售。")
            st.markdown('</div>', unsafe_allow_html=True)

    with t2:
        st.write("<br>", unsafe_allow_html=True)
        st.markdown("### 2026 全年戰略節點")
        # 簡易 Timeline 數據
        timeline_df = pd.DataFrame({
            "MONTH": ["FEB - MAR", "APRIL", "MAY - JUNE", "JULY - AUG"],
            "FOCUS": ["Ashley VIP Seeding / NYFW", "Coachella Activation", "Content Banking & Prep", "Summer Peak Sales Push"],
            "DELIVERABLES": ["High-Res Celebrity Content", "Lifestyle User Clips", "Ad-Ready Visual Assets", "Media Gift Guides"]
        })
        st.table(timeline_df)

    with t3:
        st.write("<br>", unsafe_allow_html=True)
        st.markdown("### PARTNERSHIP & RATES")
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("""
            <div class="overview-card">
                <p style="font-family:Oswald; color:#888;">MONTHLY RETAINER</p>
                <h2 style="color:#000;">$7,500+ <span style="font-size:14px;">/ Month</span></h2>
                <hr>
                <p style="font-size:13px;"><b>包含內容:</b><br>
                - 專屬 Account Manager (1-2位)<br>
                - 常規網紅 Seeding (15-20位/月)<br>
                - 媒體關係維護與主動 Pitching<br>
                - Ashley 聯名資源深度開發</p>
            </div>
            """, unsafe_allow_html=True)
        with c2:
            st.markdown("""
            <div class="overview-card">
                <p style="font-family:Oswald; color:#888;">PROJECT MANAGEMENT FEE</p>
                <h2 style="color:#000;">20% <span style="font-size:14px;">Standard Fee</span></h2>
                <hr>
                <p style="font-size:13px;"><b>活動收費邏輯:</b><br>
                - 固定策劃底費: $3,000 - $6,000<br>
                - 階梯管理費: 預算 > $50k 則調降至 15%-18%<br>
                - 包含第三方供應商管理與內容產出控管</p>
            </div>
            """, unsafe_allow_html=True)
    with t4:
        st.write("<br>", unsafe_allow_html=True)
        st.markdown("### QUEUE AGENCY | 往期活動案例庫")
        st.write("展示我們如何將品牌視覺與場景完美融合，產出高品質社交內容。")
        
        # 建立三列的畫廊佈局
        g1, g2, g3 = st.columns(3)
        
        with g1:
            # 替換為你實際的圖片路徑或 URL
            st.image("https://images.unsplash.com/photo-1511795409834-ef04bbd61622?q=80&w=500", 
                     caption="Luxury Private Dinner - NYFW 2024")
            st.image("https://images.unsplash.com/photo-1505236858219-8359eb29e329?q=80&w=500", 
                     caption="Brand Installation @ Art Basel")
        
        with g2:
            st.image("https://images.unsplash.com/photo-1540575861501-7cf05a4b125a?q=80&w=500", 
                     caption="Influencer Seeding Event - LA")
            st.image("https://images.unsplash.com/photo-1519225421980-715cb0215aed?q=80&w=500", 
                     caption="Bespoke Gifting Experience")
        
        with g3:
            st.image("https://images.unsplash.com/photo-1492684223066-81342ee5ff30?q=80&w=500", 
                     caption="Pop-up Oasis @ Coachella")
            st.image("https://images.unsplash.com/photo-1514362545857-3bc16c4c7d1b?q=80&w=500", 
                     caption="Celebrity After Party")

    # --- 5. 水印與腳註 ---
    if os.path.exists("Queue Logo.png"):
        with open("Queue Logo.png", "rb") as f:
            enc = base64.b64encode(f.read()).decode()
            st.markdown(f'<img src="data:image/png;base64,{enc}" class="logo-watermark">', unsafe_allow_html=True)