import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="LS E-Link (최종)", page_icon="☀️", layout="wide")

if "current_screen" not in st.session_state:
    st.session_state.current_screen = "🧮 맞춤형 수익 계산기"
if "show_res" not in st.session_state:
    st.session_state.show_res = False

def do_calc():
    st.session_state.show_res = True
    st.session_state.current_screen = "🧮 맞춤형 수익 계산기"

st.title("☀️ [최종 버전] LS E-Link 태양광 발전사업 영업 대시보드")
st.markdown("고객 맞춤형 수익을 계산하거나, 주요 설치 용량별 예상 수익표를 확인해 보세요.\n---")

# --- 👈 왼쪽 사이드바 ---
if os.path.exists("logo.png"): st.sidebar.image("logo.png")
elif os.path.exists("logo.jpg"): st.sidebar.image("logo.jpg")

st.sidebar.header("📊 고객사 조건 입력")
c_kw = st.sidebar.number_input("설치 용량 (kW)", value=100.0, step=10.0)
r_wt = st.sidebar.number_input("REC 가중치", value=1.5, step=0.1)
cx_in = st.sidebar.text_input("초기 총 투자비 (원)", value="150,000,000")

try:
    capex = float(cx_in.replace(",", ""))
    st.sidebar.markdown(f"**💰 적용 금액: <span style='color:#0054FF;'>{int(capex):,} 원</span>**", unsafe_allow_html=True)
except:
    st.sidebar.error("숫자만 입력해 주세요!")
    capex = 0.0

# 🔴 빨간 버튼 (투자비 바로 밑에 고정)
st.sidebar.markdown("---")
st.sidebar.button("🚀 수익성 계산하기", type="primary", use_container_width=True, on_click=do_calc)
st.sidebar.markdown("---")
st.sidebar.caption("※ 기준: 일발전 3.6시간 / SMP 100원 / REC 70,000원\n※ 면적: 1kW당 5.0㎡ (1.5평)")

# --- 🗂️ 메인 화면 ---
screen = st.radio("메뉴",["🧮 맞춤형 수익 계산기", "📊 주요 용량별 예상 수익표"], horizontal=True, label_visibility="collapsed", key="current_screen")

if screen == "🧮 맞춤형 수익 계산기":
    st.subheader("🎯 고객 맞춤형 투자 회수 기간(ROI) 분석")
    if st.session_state.show_res:
        gen = c_kw * 3.6 * 365
        smp = gen * 100
        rec = (gen / 1000) * r_wt * 70000
        prof = smp + rec
        pb = capex / prof if prof > 0 else 0
        
        st.info(f"📐 **예상 필요 설치 면적 : 약 {c_kw*5.0:,.1f} ㎡ (약 {c_kw*1.5:,.1f} 평)**")
        c1, c2 = st.columns(2)
        c1.success(f"⚡ 예상 연간 발전량\n\n{gen:,.0f} kWh")
        c1.success(f"💰 연간 SMP 수익\n\n{smp:,.0f} 원")
        c2.success(f"📜 연간 REC 수익\n\n{rec:,.0f} 원")
        c2.error(f"💵 연간 총 수익\n\n{prof:,.0f} 원")
        if pb > 0: st.warning(f"💡 **예상 투자 회수 기간 : {pb:.1f}년**")
    else:
        st.info("👈 왼쪽 사이드바에 있는 **[🚀 수익성 계산하기]** 버튼을 눌러주세요!")

elif screen == "📊 주요 용량별 예상 수익표":
    st.subheader("📈 주요 설치 용량별 예상 수익표")
    data =[]
    for c in[20, 30, 50, 70, 100, 150, 200, 300]:
        g = c * 3.6 * 365
        s = g * 100
        r = (g / 1000) * r_wt * 70000
        data.append({"설치 용량(kW)": f"{c}", "필요 면적(㎡)": f"{c*5:,.0f}", "필요 면적(평)": f"{c*1.5:,.0f}", "연간 발전량(kWh)": f"{g:,.0f}", "연간 총 수익(원)": f"{s+r:,.0f}"})
    st.dataframe(data, use_container_width=True)
