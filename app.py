import streamlit as st
import yfinance as yf
import pandas as pdp
import plotly.graph_objects as go

# إعداد الصفحة (UI Developer Task)
st.set_page_config(page_title="Stock Analysis", layout="wide")
st.title('📈 نظام تحليل بيانات البورصة')

# القائمة الجانبية (Sidebar)
st.sidebar.header("إعدادات البحث")
symbol = st.sidebar.text_input('اكتبي رمز السهم:', 'AAPL')
period = st.sidebar.selectbox('اختر الفترة الزمنية:', ['1mo', '3mo', '6mo', '1y'])

if symbol:
    try:
        # جلب البيانات (Backend Developer Task)
        stock = yf.Ticker(symbol)
        df = stock.history(period=period)
        info = stock.info

        # عرض اسم الشركة والسعر الحالي
        st.header(f"شركة: {info.get('longName', symbol)}")
        
        # توزيع البيانات في أعمدة (UI Developer Task)
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("السعر الحالي", f"${df['Close'].iloc[-1]:.2f}")
        col2.metric("أعلى سعر اليوم", f"${df['High'].iloc[-1]:.2f}")
        col3.metric("أقل سعر اليوم", f"${df['Low'].iloc[-1]:.2f}")
        col4.metric("حجم التداول", f"{df['Volume'].iloc[-1]:,}")

       # 1. رسم بياني تفاعلي مطور (Modern Visualization)
        st.subheader("📈 التحليل البصري لتحركات السهم")
        
        fig = go.Figure()
        # إضافة رسم مساحي بتدرج لوني
        fig.add_trace(go.Scatter(
            x=df.index, 
            y=df['Close'], 
            fill='tozeroy', 
            name='سعر الإغلاق',
            line=dict(color='#00d4ff', width=3),
            fillcolor='rgba(0, 212, 255, 0.2)'
        ))
        
        fig.update_layout(
            template="plotly_dark", 
            xaxis_title="التاريخ", 
            yaxis_title="السعر (USD)",
            hovermode="x unified",
            margin=dict(l=0, r=0, t=20, b=0)
        )
        st.plotly_chart(fig, use_container_width=True)

        # 2. عرض البيانات التاريخية بتنسيق احترافي (Data Analyst Task)
        st.subheader("📅 سجل البيانات التاريخية (آخر 7 أيام)")
        
        # تحويل الجدول لشكل أجمل مع تلوين القيم الأعلى
        display_df = df.tail(7)[['Open', 'High', 'Low', 'Close', 'Volume']]
        st.dataframe(
            display_df.style.format("{:.2f}").highlight_max(axis=0, color='#1e3d33'),
            use_container_width=True
        )

    except Exception as e:
        st.error(f"⚠️ خطأ: تأكدي من كتابة رمز السهم بشكل صحيح (مثل AAPL أو MSFT).") 