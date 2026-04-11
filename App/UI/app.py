import streamlit as st
import sys
import os

# ── Path Setup ───────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
API_DIR  = os.path.join(BASE_DIR, '..', 'API')
sys.path.append(API_DIR)

from predict import predict_conversion, le_channel, le_type

# ── Page Config ──────────────────────────────────────
st.set_page_config(
    page_title = "Conversion Predictor",
    page_icon  = "🎯",
    layout     = "wide"
)

st.title("🎯 Digital Marketing Campaign — Conversion Predictor")
st.markdown("Fill in the customer and campaign details to predict conversion probability.")
st.divider()

# ── Input Form ───────────────────────────────────────
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("👤 Customer Profile")
    age    = st.slider("Age", min_value=18, max_value=70, value=30,
                       help="Age of the customer")
    income = st.number_input("Annual Income (USD)", min_value=0, value=50000, step=1000,
                              help="Customer's annual income in USD")

with col2:
    st.subheader("📢 Campaign Settings")
    campaign_channel = st.selectbox("Campaign Channel",
                                     options=list(le_channel.classes_),
                                     help="Channel through which campaign is delivered")
    campaign_type    = st.selectbox("Campaign Type",
                                     options=list(le_type.classes_),
                                     help="Type of the marketing campaign")

with col3:
    st.subheader("📊 Engagement Metrics")
    email_opens        = st.number_input("Email Opens",        min_value=0, value=5,
                                          help="Times customer opened marketing emails")
    email_clicks       = st.number_input("Email Clicks",       min_value=0, value=2,
                                          help="Times customer clicked links in emails")
    website_visits     = st.number_input("Website Visits",     min_value=0, value=10,
                                          help="Number of visits to the website")
    click_through_rate = st.slider("Click Through Rate", min_value=0.0, max_value=1.0, value=0.05,
                                    help="Rate at which customer clicks on ads. E.g. 0.05 = 5%")
    previous_purchases = st.number_input("Previous Purchases", min_value=0, value=2,
                                          help="Number of previous purchases")
    loyalty_points     = st.number_input("Loyalty Points",     min_value=0, value=100,
                                          help="Loyalty points accumulated")

st.divider()

# ── Predict Button ───────────────────────────────────
if st.button("🔍 Predict Conversion", use_container_width=True):

    result = predict_conversion(
        age, income, campaign_channel, campaign_type,
        email_opens, email_clicks, website_visits,
        click_through_rate, previous_purchases, loyalty_points
    )

    # ── Output ───────────────────────────────────────
    st.divider()
    res_col1, res_col2, res_col3 = st.columns(3)

    with res_col1:
        if result['prediction'] == 1:
            st.success("✅ LIKELY TO CONVERT")
        else:
            st.error("❌ UNLIKELY TO CONVERT")

    with res_col2:
        st.metric("Conversion Probability", f"{result['probability']}%")

    with res_col3:
        st.info(result['recommendation'])

    # ── Engineered Features ──────────────────────────
    st.divider()
    st.subheader("⚙️ Internally Calculated Features")
    f1, f2, f3, f4 = st.columns(4)
    f1.metric("Email Engagement Score", result['engineered']['Email_Engagement_Score'])
    f2.metric("Site Engagement Score",  result['engineered']['Site_Engagement_Score'])
    f3.metric("Click to Conversion",    result['engineered']['Click_to_Conversion'])
    f4.metric("Customer Value Score",   result['engineered']['Customer_Value_Score'])