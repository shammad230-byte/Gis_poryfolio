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
TOOLBOX_DIR = BASE_DIR / "toolbox"

PROFILE = {
    "name_en": "Salma Ibrahim",
    "name_ar": "سلمى إبراهيم",
    "role_en": "GIS, Remote Sensing & Surveying",
    "role_ar": "نظم المعلومات الجغرافية والاستشعار عن بعد والمساحة",
    "github": "https://github.com/shammad230-byte/Gis_poryfolio",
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
        "details_en": "Full cartographic layouts covering DEM clipping, hillshade, aspect, geomorphology, and climate surfaces.",
        "details_ar": "إخراج خرائطي متكامل يشمل قص DEM، الظلال التضاريسية، الاتجاه، الجيومورفولوجيا، وتوزيعات المناخ.",
        "github_url": "https://github.com/shammad230-byte/Gis_poryfolio",
    },
    {
        "title_en": "ArcPy Python Toolbox & Geodatabase Automation",
        "title_ar": "صندوق أدوات ArcPy وأتمتة قواعد البيانات",
        "stack": "Python • arcpy • OOP • .pyt",
        "summary_en": "Custom geoprocessing tools, domains, and structured spatial editing pipelines.",
        "summary_ar": "أدوات معالجة مخصصة، نطاقات سمات، ومسارات تحرير مكانية منظمة.",
        "details_en": "Custom .pyt toolbox automating geodatabase creation, schema checks, and repeatable spatial edits.",
        "details_ar": "صندوق أدوات .pyt لأتمتة إنشاء قواعد البيانات الجغرافية وفحص البنية وتنفيذ التعديلات المكانية.",
        "github_url": "https://github.com/shammad230-byte/Gis_poryfolio",
    },
    {
        "title_en": "Satellite Imagery & Change Monitoring",
        "title_ar": "تحليل المرئيات الفضائية وتتبع التغير",
        "stack": "ENVI • Imagery • Plotly",
        "summary_en": "Mosaicking, spectral subsetting, supervised classification, and trend reports.",
        "summary_ar": "موزاييك المرئيات، الاقتطاع الطيفي، التصنيف الموجّه، وتقارير الاتجاه.",
        "details_en": "ENVI mosaic workflows, spectral subsetting, supervised classification, and interactive Plotly summaries.",
        "details_ar": "موزاييك في ENVI، اقتطاع طيفي، تصنيف موجّه، وتقارير تفاعلية عبر Plotly.",
        "github_url": "https://github.com/shammad230-byte/Gis_poryfolio",
    },
]

ATLAS_MAPS = [
    {
        "file": "Topographic.jpg",
        "fallback_file": "Topographic.png",
        "title_en": "Topographic Map",
        "title_ar": "الخريطة الطبوغرافية",
        "desc_en": "Elevation and relief layout of Egypt.",
        "desc_ar": "توزيع الارتفاعات والمظاهر التضاريسية.",
    },
    {
        "file": "Geological_formations.jpg",
        "fallback_file": "Geological_formations.png",
        "title_en": "Geological Formations",
        "title_ar": "التكوينات الجيولوجية",
        "desc_en": "Lithological units and geological structure.",
        "desc_ar": "الوحدات الصخرية والتركيب الجيولوجي.",
    },
    {
        "file": "soil type.jpg",
        "fallback_file": "soil type.png",
        "title_en": "Soil Types",
        "title_ar": "أنواع التربة",
        "desc_en": "Spatial distribution of major soil classes.",
        "desc_ar": "التوزيع المكاني لأنواع التربة الرئيسية.",
    },
    {
        "file": "rain.jpg",
        "fallback_file": "rain.png",
        "title_en": "Rainfall Distribution",
        "title_ar": "توزيع الأمطار",
        "desc_en": "Precipitation patterns across the study area.",
        "desc_ar": "أنماط التساقط المطري عبر المناطق.",
    },
    {
        "file": "Tempreture.jpg",
        "fallback_file": "Tempreture.png",
        "title_en": "Temperature Map",
        "title_ar": "خريطة الحرارة",
        "desc_en": "Thermal variation and climate gradient.",
        "desc_ar": "التباين الحراري والتدرج المناخي.",
    },
    {
        "file": "Pressure.jpg",
        "fallback_file": "Pressure.png",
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


def resolve_map_file(item: dict) -> Path | None:
    primary = ASSETS_DIR / item["file"]
    if primary.exists():
        return primary
    fallback = ASSETS_DIR / item.get("fallback_file", "")
    if item.get("fallback_file") and fallback.exists():
        return fallback
    return None


if "is_ar" not in st.session_state:
    st.session_state.is_ar = True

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
    lang = st.radio(
        "Language / اللغة",
        ["العربية", "English"],
        index=0 if st.session_state.is_ar else 1,
        horizontal=True,
    )
    st.session_state.is_ar = lang == "العربية"
    mode = st.radio(
        "Mode / الوضع",
        ["Simple", "Advanced"],
        captions=["عرض سريع وتفاعلي", "أدوات إضافية وSQL"],
    )
    st.divider()
    st.markdown(f"[GitHub]({PROFILE['github']}) • [LinkedIn]({PROFILE['linkedin']})")
    st.caption(PROFILE["email"].replace("mailto:", ""))

is_ar = st.session_state.is_ar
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

titles = [p["title_ar"] if is_ar else p["title_en"] for p in PROJECTS]
selected_title = st.selectbox(
    "اختر مشروعًا لعرض التفاصيل" if is_ar else "Select a project for details",
    titles,
)
selected_idx = titles.index(selected_title)
proj = PROJECTS[selected_idx]
st.markdown(f"#### {selected_title}")
st.write(proj["details_ar"] if is_ar else proj["details_en"])
if proj.get("github_url"):
    st.link_button("فتح على GitHub" if is_ar else "Open on GitHub", proj["github_url"])

st.divider()

st.markdown("### " + ("أداة ArcGIS Python Toolbox (.pyt)" if is_ar else "ArcGIS Python Toolbox (.pyt)"))
st.write(
    "أداة مخصصة لأتمتة التحليل المكاني والعمل داخل ArcGIS Pro (تُشغَّل محليًا وليس عبر المتصفح)."
    if is_ar
    else "Custom ArcGIS Pro Python Toolbox for spatial automation (run locally, not in-browser)."
)

toolbox_files = sorted(TOOLBOX_DIR.glob("*.pyt")) if TOOLBOX_DIR.exists() else []
if toolbox_files:
    toolbox_path = toolbox_files[0]
    st.download_button(
        label="تحميل ملف Toolbox (.pyt)" if is_ar else "Download Toolbox (.pyt)",
        data=toolbox_path.read_bytes(),
        file_name=toolbox_path.name,
        mime="text/x-python",
    )
    with st.expander("عرض كود الأداة" if is_ar else "View Toolbox Code"):
        st.code(toolbox_path.read_text(encoding="utf-8", errors="replace"), language="python")
else:
    st.caption(
        "ارفع ملف .pyt داخل مجلد toolbox/ على GitHub لتفعيل التحميل المباشر."
        if is_ar
        else "Upload the .pyt file to toolbox/ on GitHub to enable download."
    )
    with st.expander("عرض كود الأداة" if is_ar else "View Toolbox Code"):
        st.info("سيظهر الكود هنا فور رفع الملف." if is_ar else "Code will appear once uploaded.")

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
    for i in range(0, len(ATLAS_MAPS), 3):
        row_items = ATLAS_MAPS[i : i + 3]
        map_cols = st.columns(len(row_items))
        for col, item in zip(map_cols, row_items):
            img_path = resolve_map_file(item)
            item_title = item["title_ar"] if is_ar else item["title_en"]
            item_desc = item["desc_ar"] if is_ar else item["desc_en"]
            with col:
                if img_path is not None:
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