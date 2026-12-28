"""Demo dự đoán giá vé nội địa Ấn Độ từ pipeline Random Forest đã huấn luyện."""
from pathlib import Path
from hashlib import sha256

import joblib
import numpy as np
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
MODEL = ROOT / "flight_grid.joblib"
MODEL_SHA = "e6b9874de9a968ed6a76de6a867b6a73e487ce44bd2cddefa0b14e70efde8d50"
AIRLINES = {"Vistara": "Vistara", "Air India": "Air_India", "AirAsia": "AirAsia",
            "GO FIRST": "GO_FIRST", "IndiGo": "Indigo", "SpiceJet": "SpiceJet"}
CABINS = {"Phổ thông": "Economy", "Thương gia": "Business"}
TIMES = {"Sáng sớm": "Early_Morning", "Buổi sáng": "Morning", "Buổi chiều": "Afternoon",
         "Chiều tối": "Evening", "Buổi tối": "Night", "Đêm khuya": "Late_Night"}
STOPS = {"Bay thẳng": "zero", "1 điểm dừng": "one", "Từ 2 điểm dừng": "two_or_more"}


@st.cache_resource(show_spinner="Đang nạp mô hình dự đoán…")
def load_model():
    # Chỉ nạp đúng tệp đã xuất từ best_grid_model của notebook.
    digest = sha256()
    with MODEL.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)
        if digest.hexdigest() != MODEL_SHA:
            raise ValueError("Tệp mô hình không khớp với bản gốc.")
        file.seek(0)
        model = joblib.load(file)
    return model.set_params(step2__n_jobs=1)


def estimate(model, airline, cabin, departure, stops, duration, days):
    # Cùng một chuyến bay, chỉ thay số ngày đặt trước để so sánh.
    frame = pd.DataFrame({
        "airline": AIRLINES[airline], "departure_time": TIMES[departure],
        "stops": STOPS[stops], "class": CABINS[cabin],
        "duration": duration, "days_left": [days, 7, 15, 30],
    })
    # Mô hình được huấn luyện với Y = log(price).
    return np.exp(model.predict(frame[list(model.feature_names_in_)]))


def money(value):
    return f"{value:,.0f}".replace(",", ".")


def flight_time(hours):
    h, m = divmod(round(hours * 60), 60)
    return " ".join(part for part in (f"{h} giờ" if h else "", f"{m} phút" if m else "") if part)


st.set_page_config(page_title="Dự đoán giá vé máy bay", page_icon="✈️", layout="wide")
st.html(ROOT / "style.css")
st.html("""
<div class="intro">
  <div class="mark" aria-hidden="true">
  </div>
  <div><h1>Dự đoán giá vé máy bay</h1>
  <div class="sub">Ước tính giá vé một chiều cho các chuyến bay nội địa Ấn Độ.</div></div>
</div>
""")

left, right = st.columns([1.13, 1], gap="medium")
with left:
    with st.form("flight", border=True):
        st.html('<div class="form-title">Thông tin chuyến bay</div>')
        a, b = st.columns(2)
        airline = a.selectbox("Hãng bay", list(AIRLINES), key="airline")
        cabin = b.selectbox("Hạng vé", list(CABINS), key="cabin")
        c, d = st.columns(2)
        departure = c.selectbox("Giờ khởi hành", list(TIMES), index=1, key="departure")
        stops = d.selectbox("Điểm dừng", list(STOPS), key="stops")
        e, f = st.columns(2)
        duration = e.number_input("Thời lượng bay (giờ)", 0.83, 49.83, 2.25, 0.25,
                                  format="%.2f", help="Ví dụ 2,25 giờ là 2 giờ 15 phút.", key="duration")
        days = f.number_input("Đặt trước (ngày)", 1, 49, 15, 1, key="days")
        st.form_submit_button("Dự đoán giá vé", type="primary", width="stretch",
                              icon=":material/arrow_forward:", icon_position="right")

with right:
    if cabin == "Thương gia" and airline not in ("Air India", "Vistara"):
        st.warning("Dữ liệu hạng thương gia chỉ có Air India và Vistara. "
                   "Bạn hãy chọn một trong hai hãng này hoặc đổi sang hạng phổ thông.")
    else:
        try:
            model = load_model()
        except (OSError, ValueError, EOFError, ImportError):
            st.error("Không nạp được mô hình. Hãy giải nén trọn bộ demo và kiểm tra phiên bản thư viện.")
            st.stop()
        price, *others = estimate(model, airline, cabin, departure, stops, duration, days)
        comparisons = "".join(
            f'<div><span>{lead} ngày</span><strong>{money(fare)}</strong></div>'
            for lead, fare in zip((7, 15, 30), others)
        )
        st.html(f"""
        <section class="ticket" aria-label="Kết quả dự đoán" aria-live="polite">
          <div class="sky">
            <div class="eyebrow">Giá vé dự đoán</div>
            <div class="price">{money(price)} <small>INR</small></div>
            <div class="route">{airline} <span>•</span> {cabin}</div>
          </div>
          <div class="stub">
            <div class="summary">
              <div><span>Khởi hành</span><strong>{departure}</strong></div>
              <div><span>Hành trình</span><strong>{stops}</strong></div>
              <div><span>Thời lượng</span><strong>{flight_time(duration)}</strong></div>
              <div><span>Đặt trước</span><strong>{days} ngày</strong></div>
            </div>
            <div class="tear"></div>
            <div class="other-title">Giá theo thời điểm đặt vé <span>(INR)</span></div>
            <div class="other">{comparisons}</div>
          </div>
        </section>
        """)

st.html("""<div class="foot"><b>Random Forest</b> · Tối ưu bằng GridSearchCV
<span>Giá dự đoán từ dữ liệu lịch sử, có thể khác giá bán thực tế.</span></div>""")
