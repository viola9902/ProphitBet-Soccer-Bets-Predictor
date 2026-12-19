import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="ProphitBet Web",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="collapsed" # مريح للموبايل
)

st.title("⚽ ProphitBet - Web Predictor")

# القائمة الجانبية (تظهر كزر صغير على الموبايل)
with st.sidebar:
    st.header("إعدادات التوقع")
    league = st.selectbox("اختر الدوري", ["EPL", "La Liga", "Serie A", "Egyptian PL"])
    model_type = st.selectbox("النموذج", ["XGBoost", "Neural Network", "Random Forest"])

st.info("اربط هذا الزر بدوال المشروع الأساسية (Dataset/Models) لتحميل البيانات وتشغيل التنبؤ.")

if st.button("تشغيل التوقع", use_container_width=True):
    with st.spinner("جاري تحليل البيانات..."):
        # هنا تستدعي دوال ProphitBet من ملفات الريبو مباشرة
        # مثال توضيحي لشكل النتيجة:
        results = pd.DataFrame({
            "المباراة": ["Team A vs Team B", "Team C vs Team D"],
            "فوز الأرض %": [58.2, 41.0],
            "تعادل %": [24.5, 29.5],
            "فوز الضيف %": [17.3, 29.5],
        })
        st.dataframe(results, use_container_width=True)
      
