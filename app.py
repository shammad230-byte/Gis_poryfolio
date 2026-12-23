from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
st.set_page_config(
    page_title="Spatial & Data Analytics Portfolio",
    page_icon="🛰️",
    layout="wide",
)

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
ATLAS_MAPS = [
    {"file": "Topographic.jpg", "title_ar": "الخريطة الطبوغرافية", "title_en": "Topographic Map", "desc_ar": "تضاريس مصر.", "desc_en": "Egypt terrain."},
    {"file": "Geological_formations.jpg", "title_ar": "التكوينات الجيولوجية", "title_en": "Geological Formations", "desc_ar": "الطبقات الجيولوجية.", "desc_en": "Geological layers."},
    {"file": "soil type.jpg", "title_ar": "أنواع التربة", "title_en": "Soil Types", "desc_ar": "تصنيف التربة.", "desc_en": "Soil types."},
    {"file": "rain.jpg", "title_ar": "الأمطار", "title_en": "Rainfall", "desc_ar": "توزيع الأمطار.", "desc_en": "Rainfall distribution."},
    {"file": "Tempreture.jpg", "title_ar": "الحرارة", "title_en": "Temperature", "desc_ar": "درجات الحرارة.", "desc_en": "Temperature patterns."},
    {"file": "Pressure.jpg", "title_ar": "الضغط الجوي", "title_en": "Atmospheric Pressure", "desc_ar": "الضغط الجوي.", "desc_en": "Atmospheric pressure."}
]
PROFILE = {
    "name_en": "Salma Ibrahim",
    "name_ar": "سلمى إبراهيم",
    "role_en": "GIS, Remote Sensing & Surveying",
    "role_ar": "نظم المعلومات الجغرافية والاستشعار عن بعد والمساحة",
    "github": "https://github.com/",
    "linkedin": "https://www.linkedin.com/",
    "email": "mailto:you@example.com",
}

PROJECTS = [
    {
        "title_en": "Multi-Map Physical Atlas of Egypt",
        "title_ar": "أطلس مصر الطبيعية متعدد الخرائط",
        "stack": "ArcGIS Pro • DEM • Cartography",
        "summary_en": "Topography, geology, soil, rainfall, temperature, and pressure layouts.",
        "summary_ar": "خرائط الطبوغرافيا، الجيولوجيا، التربة، الأمطار، الحرارة، والضغط الجوي.",
    },
    {
        "title_en": "ArcPy Python Toolbox & Geodatabase Automation",
        "title_ar": "صندوق أدوات ArcPy وأتمتة قواعد البيانات",
        "stack": "Python • arcpy • OOP • .pyt",
        "summary_en": "Custom geoprocessing tools, domains, and structured spatial editing pipelines.",
        "summary_ar": "أدوات معالجة مخصصة، نطاقات سمات، ومسارات تحرير مكانية منظمة.",
    },
    {
        "title_en": "Satellite Imagery & Change Monitoring",
        "title_ar": "تحليل المرئيات الفضائية وتتبع التغير",
        "stack": "ENVI • Imagery • Plotly",
        "summary_en": "Mosaicking, spectral subsetting, supervised classification, and trend reports.",
        "summary_ar": "موزاييك المرئيات، الاقتطاع الطيفي، التصنيف الموجّه، وتقارير الاتجاه.",
    },
]
from pathlib import Path

TOOLBOX_PATH = Path("toolbox/your_toolbox.pyt")  # غيّري الاسم لاسم ملفك

st.markdown("### " + ("أداة ArcGIS Python Toolbox (.pyt)" if is_ar else "ArcGIS Python Toolbox (.pyt)"))
st.write(
    "أداة مخصصة لأتمتة التحليل المكاني والعمل داخل ArcGIS Pro (تُشغَّل محليًا وليس عبر المتصفح)."
    if is_ar
    else "Custom ArcGIS Pro Python Toolbox for spatial automation (run locally, not in-browser)."
)

# زر تحميل مباشر للملف
if TOOLBOX_PATH.exists():
    st.download_button(
        label="تحميل ملف Toolbox (.pyt)" if is_ar else "Download Toolbox (.pyt)",
        data=TOOLBOX_PATH.read_bytes(),
        file_name=TOOLBOX_PATH.name,
        mime="text/x-python",
    )
else:
    st.caption("ارفع ملف .pyt داخل مجلد toolbox/ على GitHub لتفعيل التحميل المباشر." if is_ar else "Upload the .pyt file to toolbox/ on GitHub to enable download.")

# عرض الكود للقراءة فقط (اختياري)
with st.expander("عرض كود الأداة" if is_ar else "View Toolbox Code"):
    if TOOLBOX_PATH.exists():
        st.code(TOOLBOX_PATH.read_text(encoding="utf-8", errors="replace"), language="python")
    else:
        st.info("سيظهر الكود هنا فور رفع الملف." if is_ar else "Code will appear once uploaded.")S
ATLAS_MAPS = [
    {
        "file": "Topographic.png",
        "title_en": "Topographic Map",
        "title_ar": "الخريطة الطبوغرافية",
        "desc_en": "Elevation and relief layout of Egypt.",
        "desc_ar": "توزيع الارتفاعات والمظاهر التضاريسية.",
    },
    {
        "file": "Geological_formations.png",
        "title_en": "Geological Formations",
        "title_ar": "التكوينات الجيولوجية",
        "desc_en": "Lithological units and geological structure.",
        "desc_ar": "الوحدات الصخرية والتركيب الجيولوجي.",
    },
    {
        "file": "soil type.png",
        "title_en": "Soil Types",
        "title_ar": "أنواع التربة",
        "desc_en": "Spatial distribution of major soil classes.",
        "desc_ar": "التوزيع المكاني لأنواع التربة الرئيسية.",
    },
    {
        "file": "rain.png",
        "title_en": "Rainfall Distribution",
        "title_ar": "توزيع الأمطار",
        "desc_en": "Precipitation patterns across the study area.",
        "desc_ar": "أنماط التساقط المطري عبر المناطق.",
    },
    {
        "file": "Tempreture.png",
        "title_en": "Temperature Map",
        "title_ar": "خريطة الحرارة",
        "desc_en": "Thermal variation and climate gradient.",
        "desc_ar": "التباين الحراري والتدرج المناخي.",
    },
    {
        "file": "Pressure.png",
        "title_en": "Atmospheric Pressure",
        "title_ar": "الضغط الجوي",
        "desc_en": "Surface pressure distribution map.",
        "desc_ar": "خريطة توزيع الضغط الجوي.",
    },
]
def show_map(source, caption: str, max_width: int = 1600):
    with Image.open(source) as img:
        img = img.convert("RGB")
        if img.width > max_width:
            ratio = max_width / img.width
            img = img.resize((max_width, int(img.height * ratio)), Image.Resampling.LANCZOS)
        st.image(img, caption=caption, use_container_width=True)
st.markdown(
    """
    <style>
      .block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1180px; }
      section[data-testid="stSidebar"] {
        background-color: #0b1b29;
        border-right: 1px solid rgba(230,241,245,0.08);
      }
      .hero-card {
        background: linear-gradient(135deg, rgba(13,32,48,0.95), rgba(7,19,29,0.98));
        border: 1px solid rgba(45,212,191,0.28);
        border-radius: 16px;
        padding: 28px 32px;
        margin-bottom: 20px;
      }
      .step-box {
        background: rgba(13,32,48,0.72);
        border: 1px solid rgba(230,241,245,0.10);
        border-radius: 12px;
        padding: 14px 16px;
        height: 100%;
      }
      .proj-card {
        background: rgba(13,32,48,0.78);
        border: 1px solid rgba(230,241,245,0.12);
        border-radius: 14px;
        padding: 18px 20px;
        margin-bottom: 14px;
      }
      selected = st.selectbox(
    "اختر مشروعًا لعرض التفاصيل" if is_ar else "Select a project for details",
    [p["title"] for p in PROJECTS],
)
proj = next((p for p in PROJECTS if p["title"] == selected), PROJECTS[0])

st.markdown(f"### {proj['title']}")
st.write(proj["details"])
if proj.get("github_url"):
    st.link_button("فتح على GitHub" if is_ar else "Open on GitHub", proj["github_url"])
      .tag {
        display: inline-block;
        font-size: 12px;
        color: #2dd4bf;
        background: rgba(45,212,191,0.12);
        border: 1px solid rgba(45,212,191,0.28);
        padding: 3px 10px;
        border-radius: 999px;
        margin-bottom: 10px;
      }
      div[data-testid="stMetric"] {
        background: rgba(13,32,48,0.72);
        border: 1px solid rgba(230,241,245,0.10);
        border-radius: 12px;
        padding: 14px 16px;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    lang = st.radio("Language / اللغة", ["العربية", "English"], horizontal=True)
    is_ar = lang == "العربية"
    mode = st.radio(
        "Mode / الوضع",
        ["Simple", "Advanced"],
        captions=["عرض سريع وتفاعلي", "أدوات إضافية وSQL"],
    )
    st.divider()
    st.markdown(f"[GitHub]({PROFILE['github']}) • [LinkedIn]({PROFILE['linkedin']})")
    st.caption(PROFILE["email"].replace("mailto:", ""))

is_ar = lang == "العربية"
name = PROFILE["name_ar"] if is_ar else PROFILE["name_en"]
role = PROFILE["role_ar"] if is_ar else PROFILE["role_en"]

hero_desc = (
    "أحوّل البيانات المكانية والجدولية إلى خرائط، مؤشرات، وتقارير واضحة قابلة للتنفيذ."
    if is_ar
    else "Turning spatial and tabular datasets into clear maps, KPIs, and decision-ready reports."
)
s1_title = "١. اختر مشروعًا أو ملفًا" if is_ar else "1. Pick a project or file"
s1_sub = "CSV / Excel أو دراسات حالة" if is_ar else "CSV/Excel or case studies"
s2_title = "٢. راجع الملخص" if is_ar else "2. Inspect the summary"
s2_sub = "مؤشرات واتجاهات فورية" if is_ar else "Instant KPIs and trends"
s3_title = "٣. شارك النتيجة" if is_ar else "3. Share & verify"
s3_sub = "جاهز للعرض والتقييم" if is_ar else "Portfolio-ready output"

st.markdown(
    f"""
    <div class="hero-card">
      <div class="tag">{role}</div>
      <h1 style="margin:0 0 8px 0; font-size:2.1rem;">{name}</h1>
      <p style="margin:0 0 18px 0; color:#b7cbd4; font-size:1.05rem;">{hero_desc}</p>
      <div style="display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:12px;">
        <div class="step-box"><b>{s1_title}</b><br><span style="color:#9fb6c2; font-size:0.9rem;">{s1_sub}</span></div>
        <div class="step-box"><b>{s2_title}</b><br><span style="color:#9fb6c2; font-size:0.9rem;">{s2_sub}</span></div>
        <div class="step-box"><b>{s3_title}</b><br><span style="color:#9fb6c2; font-size:0.9rem;">{s3_sub}</span></div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

k1, k2, k3, k4 = st.columns(4)
k1.metric("Projects" if not is_ar else "المشاريع", "12+")
k2.metric("Core Stack" if not is_ar else "الأدوات", "ArcPy")
k3.metric("Visuals" if not is_ar else "التصور", "Plotly")
k4.metric("Focus" if not is_ar else "التركيز", "Spatial QA")

st.markdown("### " + ("المشاريع المختارة" if is_ar else "Featured Projects"))
cols = st.columns(3)
for col, p in zip(cols, PROJECTS):
    p_title = p["title_ar"] if is_ar else p["title_en"]
    p_summary = p["summary_ar"] if is_ar else p["summary_en"]
    with col:
        st.markdown(
            f"""
            <div class="proj-card">
              <div class="tag">{p["stack"]}</div>
              <h4 style="margin:0 0 8px 0;">{p_title}</h4>
              <p style="margin:0; color:#b7cbd4; font-size:0.93rem;">{p_summary}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("### " + ("معرض خرائط أطلس مصر الطبيعية" if is_ar else "Atlas of Egypt Showcase"))
atlas_uploads = st.file_uploader(
    "رفع صور خرائط للمعاينة الفورية (اختياري)" if is_ar else "Upload map images for live preview (optional)",
    type=["png", "jpg", "jpeg"],
    accept_multiple_files=True,
)

if atlas_uploads:
    up_cols = st.columns(min(3, len(atlas_uploads)))
    for idx, img_file in enumerate(atlas_uploads):
        with up_cols[idx % len(up_cols)]:
            show_map(img_file, img_file.name)
else:
        row_items = ATLAS_MAPS[i : i + 3]
        map_cols = st.columns(len(row_items))
        for col, item in zip(map_cols, row_items):
            img_path = ASSETS_DIR / item["file"]
            item_title = item["title_ar"] if is_ar else item["title_en"]
            item_desc = item["desc_ar"] if is_ar else item["desc_en"]
            with col:
                if img_path.exists():
                    show_map(img_path, item_title)
                else:
                    st.markdown(
                        f"""
                        <div class="proj-card">
                          <div class="tag">assets/{item["file"]}</div>
                          <h4 style="margin:0 0 6px 0;">{item_title}</h4>
                          <p style="margin:0; color:#9fb6c2; font-size:0.9rem;">{item_desc}</p>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

st.markdown("### " + ("معمل البيانات التفاعلي" if is_ar else "Interactive Data Lab"))
uploaded = st.file_uploader(
    "ارفع ملف CSV أو Excel للمعاينة السريعة" if is_ar else "Upload a CSV or Excel file",
    type=["csv", "xlsx"],
)

if uploaded is not None:
    df = pd.read_csv(uploaded) if uploaded.name.endswith(".csv") else pd.read_excel(uploaded)
    st.success(("تم تحميل الملف: " if is_ar else "Loaded: ") + uploaded.name)
    num_cols = df.select_dtypes(include=np.number).columns.tolist()
    if len(num_cols) >= 1:
        target = st.selectbox("العمود الرقمي" if is_ar else "Numeric column", num_cols)
        fig = px.line(df, y=target, template="plotly_dark")
        fig.update_layout(paper_bgcolor="#07131d", plot_bgcolor="#0d2030")
        st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df.head(15), use_container_width=True)
else:
    years = np.arange(1996, 2026)
    rng = np.random.default_rng(42)
    series = 21.4 + np.linspace(0, 0.9, len(years)) + rng.normal(0, 0.35, len(years))
    sample_df = pd.DataFrame({"Year": years, "Mean_Value": np.round(series, 2)})
    fig = px.line(
        sample_df,
        x="Year",
        y="Mean_Value",
        title="مثال: اتجاه زمني (1996–2025)" if is_ar else "Sample Trend (1996–2025)",
        template="plotly_dark",
    )
    fig.update_layout(paper_bgcolor="#07131d", plot_bgcolor="#0d2030")
    st.plotly_chart(fig, use_container_width=True)

if mode == "Advanced":
    st.divider()
    st.markdown("### " + ("أدوات متقدمة (SQL & A/B)" if is_ar else "Advanced Toolkit (SQL & A/B)"))
    tab_sql, tab_ab = st.tabs(["SQL Snippet", "A/B Quick Check"])
    with tab_sql:
        st.code(
            """SELECT region, ROUND(AVG(value), 2) AS avg_val
FROM observations
GROUP BY region
ORDER BY avg_val DESC;""",
            language="sql",
        )
    with tab_ab:
        c1, c2 = st.columns(2)
        n_a = c1.number_input("Visitors A", min_value=10, value=1000)
        conv_a = c2.number_input("Conversions A", min_value=0, value=120)
        c3, c4 = st.columns(2)
        n_b = c3.number_input("Visitors B", min_value=10, value=1000)
        conv_b = c4.number_input("Conversions B", min_value=0, value=155)
        st.info(f"Rate A: {conv_a/n_a:.2%}  |  Rate B: {conv_b/n_b:.2%}")