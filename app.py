import streamlit as st
import pickle
import pandas as pd

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Car Price Predictor",
    page_icon="🚘",
    layout="centered"
)

# =====================================================
# LOAD MODEL
# =====================================================

@st.cache_resource
def load_model():
    try:
        with open("car_price_model.pkl", "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        st.error("❌ Model file 'car_price_model.pkl' not found!")
        st.stop()

model = load_model()

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;600;700&display=swap');

*{margin:0;padding:0;box-sizing:border-box;}

html, body, [class*="css"]{
    font-family:'Inter',sans-serif !important;
}

/* ---- Background ---- */

.stApp{
    background:#09090B;
    color:#FAFAFA;
}

/* ---- Hide Defaults ---- */

#MainMenu, footer, header[data-testid="stHeader"]{
    visibility:hidden !important;
    height:0 !important;
}

/* ---- Container ---- */

.block-container{
    max-width:720px;
    padding-top:3rem;
    padding-bottom:3rem;
}

/* ---- Title ---- */

.page-title{
    font-size:40px;
    font-weight:800;
    text-align:center;
    color:#FAFAFA;
    letter-spacing:-1.5px;
    margin-bottom:6px;
}

.page-subtitle{
    text-align:center;
    font-size:15px;
    color:#71717A;
    margin-bottom:40px;
    font-weight:400;
}

/* ---- Card ---- */

.card{
    background:rgba(24,24,27,0.8);
    border:1px solid rgba(63,63,70,0.4);
    border-radius:20px;
    padding:32px;
    margin-bottom:24px;
}

.card-label{
    font-size:11px;
    font-weight:600;
    text-transform:uppercase;
    letter-spacing:1.2px;
    color:#52525B;
    margin-bottom:24px;
    display:flex;
    align-items:center;
    gap:8px;
}

.card-label::after{
    content:'';
    flex:1;
    height:1px;
    background:rgba(63,63,70,0.5);
}

/* ---- Inputs ---- */

label{
    color:#A1A1AA !important;
    font-weight:500 !important;
    font-size:13px !important;
}

.stNumberInput > div > div > div > input{
    background:rgba(9,9,11,0.6) !important;
    border:1px solid rgba(63,63,70,0.5) !important;
    border-radius:10px !important;
    color:#FAFAFA !important;
    font-family:'JetBrains Mono',monospace !important;
    font-size:14px !important;
    padding:10px 14px !important;
    min-height:44px !important;
    transition:border-color 0.2s ease !important;
}

.stNumberInput > div > div > div > input:focus{
    border-color:rgba(99,102,241,0.5) !important;
    box-shadow:0 0 0 3px rgba(99,102,241,0.08) !important;
}

/* ---- Selectbox Trigger (closed state) ---- */

.stSelectbox > div > div{
    background:rgba(9,9,11,0.6) !important;
    border:1px solid rgba(63,63,70,0.5) !important;
    border-radius:10px !important;
    color:#FAFAFA !important;
    font-size:14px !important;
    min-height:44px !important;
    transition:border-color 0.2s ease !important;
}

.stSelectbox > div > div:focus-within{
    border-color:rgba(99,102,241,0.5) !important;
    box-shadow:0 0 0 3px rgba(99,102,241,0.08) !important;
}

.stSelectbox svg{
    fill:#52525B !important;
}

/* ---- Selectbox Dropdown (open state) ---- */

div[data-baseweb="popover"]{
    z-index:9999 !important;
}

div[data-baseweb="popover"] > div{
    background:#18181B !important;
    border:1px solid rgba(63,63,70,0.6) !important;
    border-radius:12px !important;
    box-shadow:0 16px 48px rgba(0,0,0,0.5) !important;
    overflow:hidden !important;
}

div[data-baseweb="popover"] ul{
    background:#18181B !important;
    padding:6px !important;
}

div[data-baseweb="popover"] ul li{
    background:transparent !important;
    color:#A1A1AA !important;
    font-family:'Inter',sans-serif !important;
    font-size:14px !important;
    padding:10px 14px !important;
    border-radius:8px !important;
    margin:2px 0 !important;
    transition:all 0.15s ease !important;
}

div[data-baseweb="popover"] ul li:hover{
    background:rgba(99,102,241,0.1) !important;
    color:#FAFAFA !important;
}

div[data-baseweb="popover"] ul li[class*="selected"],
div[data-baseweb="popover"] ul li[aria-selected="true"]{
    background:rgba(99,102,241,0.15) !important;
    color:#FAFAFA !important;
    font-weight:600 !important;
}

div[data-baseweb="popover"] ul li[class*="highlighted"],
div[data-baseweb="popover"] ul li[class*="focused"]{
    background:rgba(99,102,241,0.1) !important;
    color:#FAFAFA !important;
}

/* ---- Slider ---- */

.stSlider [data-baseweb="slider"] [data-baseweb="slider-track"]{
    background:rgba(63,63,70,0.5) !important;
    height:4px !important;
    border-radius:10px !important;
}

.stSlider [data-baseweb="slider"] [data-baseweb="slider-thumb"]{
    background:#FAFAFA !important;
    width:18px !important;
    height:18px !important;
    border:none !important;
    box-shadow:0 1px 6px rgba(0,0,0,0.4) !important;
}

.stSlider [data-baseweb="slider"] div[style*="width:"][style*="%"]{
    background:#6366F1 !important;
}

/* ---- Button ---- */

div.stFormSubmitButton > button{
    width:100%;
    height:50px;
    border:none;
    border-radius:12px;
    background:#FAFAFA;
    color:#09090B;
    font-size:14px;
    font-weight:700;
    letter-spacing:0.3px;
    cursor:pointer;
    transition:all 0.2s ease;
}

div.stFormSubmitButton > button:hover{
    background:#E4E4E7;
    transform:translateY(-1px);
}

/* ---- Result ---- */

.result-card{
    background:rgba(24,24,27,0.8);
    border:1px solid rgba(99,102,241,0.25);
    border-radius:20px;
    padding:36px;
    text-align:center;
    margin-bottom:24px;
}

.result-tag{
    display:inline-block;
    font-size:11px;
    font-weight:600;
    text-transform:uppercase;
    letter-spacing:1px;
    color:#818CF8;
    background:rgba(99,102,241,0.1);
    border:1px solid rgba(99,102,241,0.2);
    padding:4px 14px;
    border-radius:100px;
    margin-bottom:20px;
}

.result-amount{
    font-family:'JetBrains Mono',monospace;
    font-size:44px;
    font-weight:700;
    color:#FAFAFA;
    letter-spacing:-2px;
    margin-bottom:6px;
}

.result-compare{
    font-size:13px;
    color:#52525B;
}

.result-compare s{color:#3F3F46;}
.result-compare .save{color:#34D399;font-weight:600;}

/* ---- Metrics Row ---- */

.metrics-row{
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:12px;
    margin-bottom:24px;
}

.metric-box{
    background:rgba(24,24,27,0.8);
    border:1px solid rgba(63,63,70,0.4);
    border-radius:14px;
    padding:18px 14px;
    text-align:center;
}

.metric-val{
    font-family:'JetBrains Mono',monospace;
    font-size:18px;
    font-weight:700;
    color:#FAFAFA;
    margin-bottom:4px;
}

.metric-lbl{
    font-size:11px;
    color:#52525B;
    text-transform:uppercase;
    letter-spacing:0.5px;
}

/* ---- Sidebar ---- */

section[data-testid="stSidebar"]{
    background:rgba(9,9,11,0.95) !important;
    border-right:1px solid rgba(39,39,42,0.8) !important;
}

section[data-testid="stSidebar"] *{
    color:#71717A !important;
    font-size:13px !important;
}

section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3{
    color:#A1A1AA !important;
}

.sb-block{
    background:rgba(24,24,27,0.6);
    border:1px solid rgba(39,39,42,0.8);
    border-radius:12px;
    padding:14px 16px;
    margin-bottom:12px;
}

.sb-block h4{
    font-size:10px !important;
    text-transform:uppercase !important;
    letter-spacing:1px !important;
    color:#52525B !important;
    margin-bottom:10px !important;
}

.sb-row{
    display:flex;
    justify-content:space-between;
    padding:5px 0;
    border-bottom:1px solid rgba(39,39,42,0.5);
    font-size:12px !important;
}

.sb-row:last-child{border-bottom:none;}
.sb-row .k{color:#52525B !important;}
.sb-row .v{color:#A1A1AA !important;font-weight:600 !important;}

.sb-tag{
    display:inline-block;
    background:rgba(63,63,70,0.3);
    color:#71717A !important;
    font-size:11px !important;
    padding:2px 8px;
    border-radius:5px;
    margin:2px;
}

/* ---- Responsive ---- */

@media(max-width:600px){
    .metrics-row{grid-template-columns:1fr;}
    .page-title{font-size:30px;}
    .result-amount{font-size:34px;}
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="page-title">Car Price Predictor</div>
<div class="page-subtitle">Accurate AI-powered resale valuation in seconds</div>
""", unsafe_allow_html=True)

# =====================================================
# FORM
# =====================================================

st.markdown("""
<div class="card">
    <div class="card-label">Vehicle Details</div>
""", unsafe_allow_html=True)

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        present_price = st.number_input(
            "Present Price (Lakhs)",
            min_value=0.1, max_value=100.0,
            value=5.0, step=0.1, format="%.1f"
        )
        driven_kms = st.number_input(
            "Driven Kilometers",
            min_value=0, max_value=500000,
            value=25000, step=1000
        )
        owner = st.selectbox(
            "Previous Owners",
            [0, 1, 2, 3],
            format_func=lambda x: [
                "First Owner", "Second Owner",
                "Third Owner", "Fourth+ Owner"
            ][x]
        )

    with col2:
        fuel_type = st.selectbox(
            "Fuel Type",
            ["Petrol", "Diesel", "CNG"]
        )
        selling_type = st.selectbox(
            "Seller Type",
            ["Dealer", "Individual"]
        )
        transmission = st.selectbox(
            "Transmission",
            ["Manual", "Automatic"]
        )

    car_age = st.slider(
        "Car Age (Years)",
        0, 25, 3, step=1
    )

    predict_button = st.form_submit_button("Predict Price →")

st.markdown("</div>", unsafe_allow_html=True)

# =====================================================
# PREDICTION
# =====================================================

if predict_button:

    if present_price <= 0:
        st.warning("Please enter a valid price greater than 0.")
        st.stop()

    # Encoding
    fuel_map = {"CNG": 0, "Diesel": 1, "Petrol": 2}
    fuel = fuel_map.get(fuel_type, 0)
    sell = 1 if selling_type == "Individual" else 0
    trans = 1 if transmission == "Manual" else 0

    # Predict
    input_data = pd.DataFrame([[
        50, present_price, driven_kms,
        fuel, sell, trans, owner, car_age
    ]], columns=[
        'Car_Name', 'Present_Price', 'Driven_kms',
        'Fuel_Type', 'Selling_type', 'Transmission',
        'Owner', 'Car_Age'
    ])

    prediction = max(0.0, float(model.predict(input_data)[0]))

    # Metrics
    depreciation = ((present_price - prediction) / present_price) * 100
    retention = 100 - depreciation
    savings = present_price - prediction

    # ---- Result Card ----
    st.markdown(f"""
    <div class="result-card">
        <div class="result-tag">Estimated Value</div>
        <div class="result-amount">₹ {prediction:,.2f}L</div>
        <div class="result-compare">
            <s>₹ {present_price:,.2f}L</s>&nbsp;&nbsp;
            <span class="save">Save ₹ {max(0,savings):,.2f}L</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ---- Metrics ----
    st.markdown(f"""
    <div class="metrics-row">
        <div class="metric-box">
            <div class="metric-val">{depreciation:.1f}%</div>
            <div class="metric-lbl">Depreciation</div>
        </div>
        <div class="metric-box">
            <div class="metric-val">{retention:.1f}%</div>
            <div class="metric-lbl">Value Retained</div>
        </div>
        <div class="metric-box">
            <div class="metric-val">{car_age}yr</div>
            <div class="metric-lbl">Vehicle Age</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.markdown("""
<div class="sb-block">
    <h4>Model</h4>
    <div class="sb-row"><span class="k">Algorithm</span><span class="v">Random Forest</span></div>
    <div class="sb-row"><span class="k">R² Score</span><span class="v">0.985</span></div>
    <div class="sb-row"><span class="k">MAE</span><span class="v">0.42L</span></div>
</div>

<div class="sb-block">
    <h4>Features</h4>
    <span class="sb-tag">Present Price</span>
    <span class="sb-tag">Driven KMs</span>
    <span class="sb-tag">Fuel Type</span>
    <span class="sb-tag">Seller Type</span>
    <span class="sb-tag">Transmission</span>
    <span class="sb-tag">Owners</span>
    <span class="sb-tag">Car Age</span>
</div>

<div class="sb-block">
    <h4>Encoding</h4>
    <div class="sb-row"><span class="k">CNG / Diesel / Petrol</span><span class="v">0 / 1 / 2</span></div>
    <div class="sb-row"><span class="k">Dealer / Individual</span><span class="v">0 / 1</span></div>
    <div class="sb-row"><span class="k">Auto / Manual</span><span class="v">0 / 1</span></div>
</div>

<div class="sb-block">
    <h4>Tips</h4>
    <p style="font-size:12px;color:#52525B !important;line-height:1.7;">
    Diesel retains higher value.<br>
    Single-owner cars sell faster.<br>
    First 3 years = steepest drop.
    </p>
</div>
""", unsafe_allow_html=True)