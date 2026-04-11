import joblib
import numpy as np
import pandas as pd
import os

# ── Load all saved files ─────────────────────────────
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))  # App/API/
MODELS_DIR = os.path.join(BASE_DIR, '..', '..', 'Models')

model      = joblib.load(os.path.join(MODELS_DIR, 'conversion_model.pkl'))
le_channel = joblib.load(os.path.join(MODELS_DIR, 'le_channel.pkl'))
le_type    = joblib.load(os.path.join(MODELS_DIR, 'le_type.pkl'))
scaler     = joblib.load(os.path.join(MODELS_DIR, 'scaler.pkl'))
medians    = joblib.load(os.path.join(MODELS_DIR, 'medians.pkl'))


def predict_conversion(age, income, campaign_channel, campaign_type,
                        email_opens, email_clicks, website_visits,
                        click_through_rate, previous_purchases, loyalty_points):
    """
    Takes raw user inputs from Streamlit,
    performs feature engineering internally,
    and returns prediction + probability + recommendation.
    """

    # ── Feature Engineering ──────────────────────────
    email_engagement = email_opens + email_clicks
    site_engagement  = website_visits * medians['pages_per_visit'] * medians['time_on_site']
    click_to_conv    = medians['conversion_rate'] / (click_through_rate + 1e-5)
    customer_value   = previous_purchases * loyalty_points

    # ── Encode Categoricals ──────────────────────────
    channel_encoded  = le_channel.transform([campaign_channel])[0]
    type_encoded     = le_type.transform([campaign_type])[0]

    # ── Build Input DataFrame ────────────────────────
    input_data = pd.DataFrame([[
        age, income, channel_encoded, type_encoded,
        email_engagement, site_engagement,
        click_to_conv, customer_value
    ]], columns=[
        'Age', 'Income', 'CampaignChannel', 'CampaignType',
        'Email_Engagement_Score', 'Site_Engagement_Score',
        'Click_to_Conversion', 'Customer_Value_Score'
    ])

    # ── Predict ──────────────────────────────────────
    probability = model.predict_proba(input_data)[0][1]
    prediction  = model.predict(input_data)[0]

    # ── Recommendation ───────────────────────────────
    if probability >= 0.70:
        recommendation = "💡 High Value Target — Prioritize ad spend"
    elif probability >= 0.40:
        recommendation = "⚠️ Medium Priority — Consider lower ad spend"
    else:
        recommendation = "🚫 Low Priority — Skip or use low-cost channel"

    # ── Engineered Features (for display) ────────────
    engineered = {
        'Email_Engagement_Score' : round(email_engagement, 2),
        'Site_Engagement_Score'  : round(site_engagement,  2),
        'Click_to_Conversion'    : round(click_to_conv,    2),
        'Customer_Value_Score'   : round(customer_value,   2)
    }

    return {
        'prediction'    : int(prediction),
        'probability'   : round(float(probability) * 100, 1),
        'recommendation': recommendation,
        'engineered'    : engineered
    }