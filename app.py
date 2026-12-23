from pathlib import Path
import folium
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from PIL import Image
from scipy.spatial import cKDTree
from streamlit_folium import st_folium

Image.MAX_IMAGE_PIXELS = None
st.set_page_config(
    page_title="Salma Ibrahim | Spatial & Data Analytics",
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
    {"file": "Topographic.jpg", "fallback_file": "Topographic.png", "title_en": "Topographic Map", "title_ar": "الخريطة الطبوغرافية", "desc_en": "Elevation and relief layout of Egypt.", "desc_ar": "توزيع الارتفاعات والمظاهر التضاريسية."},
    {"file": "Geological_formations.jpg", "fallback_file": "Geological_formations.png", "title_en": "Geological Formations", "title_ar": "التكوينات الجيولوجية", "desc_en": "Lithological units and geological structure.", "desc_ar": "الوحدات الصخرية والتركيب الجيولوجي."},
    {"file": "soil type.jpg", "fallback_file": "soil type.png", "title_en": "Soil Types", "title_ar": "أنواع التربة", "desc_en": "Spatial distribution of major soil classes.", "desc_ar": "التوزيع المكاني لأنواع التربة الرئيسية."},
    {"file": "rain.jpg", "fallback_file": "rain.png", "title_en": "Rainfall Distribution", "title_ar": "توزيع الأمطار", "desc_en": "Precipitation patterns across the study area.", "desc_ar": "أنماط التساقط المطري عبر المناطق."},
    {"file": "Tempreture.jpg", "fallback_file": "Tempreture.png", "title_en": "Temperature Map", "title_ar": "خريطة الحرارة", "desc_en": "Thermal variation and climate gradient.", "desc_ar": "التباين الحراري والتدرج المناخي."},
    {"file": "Pressure.jpg", "fallback_file": "Pressure.png", "title_en": "Atmospheric Pressure", "title_ar": "الضغط الجوي", "desc_en": "Surface pressure distribution map.", "desc_ar": "خريطة توزيع الضغط الجوي."},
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


def compute_idw_grid(lon, lat, vals, res=120, power=2.0, k=8):
    lon_min, lon_max = float(np.min(lon)), float(np.max(lon))
    lat_min, lat_max = float(np.min(lat)), float(np.max(lat))
    gx, gy = np.meshgrid(
        np.linspace(lon_min, lon_max, res),
        np.linspace(lat_min, lat_max, res),
    )
    pts = np.column_stack([lon, lat])
    tree = cKDTree(pts)
    query_pts = np.column_stack([gx.ravel(), gy.ravel()])
    k_eff = min(k, len(pts))
    dists, idxs = tree.query(query_pts, k=k_eff)
    if k_eff == 1:
        dists = dists[:, None]
        idxs = idxs[:, None]
    eps = 1e-9
    weights = 1.0 / np.maximum(dists, eps) ** power
    exact = dists < eps
    grid_vals = np.sum(weights * vals[idxs], axis=1) / np.sum(weights, axis=1)
    if np.any(exact):
        row_has_exact = np.any(exact, axis=1)
        first_idx = np.argmax(exact[row_has_exact], axis=1)
        grid_vals[row_has_exact] = vals[idxs[row_has_exact, first_idx]]
    return gx, gy, grid_vals.reshape(gx.shape)


if "is_ar" not in st.session_state:
    st.session_state.is_ar = True

st.markdown(
    """
    <style>
      .block-container { padding-top: 1.8rem; padding-bottom: 3rem; max-width: 1200px; }
      section[data-testid="stSidebar"] {
        background-color: #0b1b29;
        border-right: 1px solid rgba(230,241,245,0.08);
      }
      .hero-card {
        background: linear-gradient(135deg, rgba(13,32,48,0.95), rgba(7,19,29,0.98));
        border: 1px solid rgba(45,212,191,0.28);
        border-radius: 16px;
        padding: 26px 30px;
        margin-bottom: 18px;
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
        captions=["عرض سريع وتفاعلي", "خرائط، IDW، وملفات"],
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
selected_title = st.selectbox("اختر مشروعًا لعرض التفاصيل" if is_ar else "Select a project for details", titles)
proj = PROJECTS[titles.index(selected_title)]
st.markdown(f"#### {selected_title}")
st.write(proj["details_ar"] if is_ar else proj["details_en"])
if proj.get("github_url"):
    st.link_button("فتح على GitHub" if is_ar else "Open on GitHub", proj["github_url"])

st.divider()

st.markdown("### " + ("أداة ArcGIS Python Toolbox (.pyt)" if is_ar else "ArcGIS Python Toolbox (.pyt)"))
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
    st.caption("ارفع ملف .pyt داخل مجلد toolbox/ على GitHub لتفعيل التحميل المباشر." if is_ar else "Upload the .pyt file to toolbox/ on GitHub to enable download.")

st.markdown("### " + ("معرض خرائط أطلس مصر الطبيعية" if is_ar else "Atlas of Egypt Showcase"))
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

if mode == "Advanced":
    st.divider()
    st.markdown("### " + ("معمل البيانات والخرائط التفاعلية" if is_ar else "Interactive Spatial & Data Lab"))
    uploaded = st.file_uploader(
        "ارفع ملف CSV أو Excel (يفضل أن يحتوي على lat و lon وقيمة رقمية)" if is_ar else "Upload CSV/Excel (ideally with lat, lon, and numeric value)",
        type=["csv", "xlsx"],
    )

    if uploaded is not None:
        df = pd.read_csv(uploaded) if uploaded.name.endswith(".csv") else pd.read_excel(uploaded)
        st.success(("تم تحميل الملف: " if is_ar else "Loaded: ") + uploaded.name)
    else:
        rng = np.random.default_rng(42)
        lats = rng.uniform(23.5, 31.3, 180)
        lons = rng.uniform(25.5, 34.2, 180)
        vals = 28.5 - 0.55 * (lats - 23.5) + 0.15 * (lons - 30.0) + rng.normal(0, 0.4, 180)
        df = pd.DataFrame({"lat": lats, "lon": lons, "temp_c": np.round(vals, 2)})
        st.caption("عرض تجريبي لنقاط حرارة في مصر — ارفعي ملفك لتطبيق التحليل على بياناتك." if is_ar else "Sample Egypt points — upload your file to analyze your own data.")

    cols_all = df.columns.tolist()
    num_cols = df.select_dtypes(include=np.number).columns.tolist()
    lat_guess = next((c for c in cols_all if "lat" in c.lower() or c.lower() == "y"), cols_all[0])
    lon_guess = next((c for c in cols_all if "lon" in c.lower() or c.lower() == "x"), cols_all[min(1, len(cols_all) - 1)])

    c1, c2, c3 = st.columns(3)
    lat_col = c1.selectbox("Latitude / Y", cols_all, index=cols_all.index(lat_guess))
    lon_col = c2.selectbox("Longitude / X", cols_all, index=cols_all.index(lon_guess))
    val_col = c3.selectbox("Value column", num_cols if num_cols else cols_all)

    clean = df[[lat_col, lon_col, val_col]].dropna()
    clean[lat_col] = pd.to_numeric(clean[lat_col], errors="coerce")
    clean[lon_col] = pd.to_numeric(clean[lon_col], errors="coerce")
    clean[val_col] = pd.to_numeric(clean[val_col], errors="coerce")
    clean = clean.dropna()

    if len(clean) >= 3:
        m = folium.Map(location=[float(clean[lat_col].mean()), float(clean[lon_col].mean())], zoom_start=6, tiles="CartoDB dark_matter")
        for _, r in clean.head(400).iterrows():
            folium.CircleMarker(
                location=[float(r[lat_col]), float(r[lon_col])],
                radius=3,
                color="#2dd4bf",
                fill=True,
                fill_opacity=0.85,
                popup=f"{val_col}: {r[val_col]:.2f}",
            ).add_to(m)
        st_folium(m, use_container_width=True, height=400)

        p1, p2, p3, p4 = st.columns(4)
        res = p1.slider("Grid Resolution", 60, 220, 120, step=20)
        power = p2.slider("IDW Power (p)", 1.0, 4.0, 2.0, step=0.25)
        k = p3.slider("Nearest Neighbors (k)", 3, 20, 8)
        interval = p4.number_input("Contour Interval", min_value=0.1, value=1.0, step=0.5)

        gx, gy, gz = compute_idw_grid(clean[lon_col].to_numpy(), clean[lat_col].to_numpy(), clean[val_col].to_numpy(), res=res, power=power, k=k)
        fig, ax = plt.subplots(figsize=(10, 4.6), facecolor="#07131d")
        ax.set_facecolor("#0d2030")
        im = ax.contourf(gx, gy, gz, levels=18, cmap="RdYlBu_r")
        levels = np.arange(np.nanmin(gz), np.nanmax(gz) + interval, interval)
        if len(levels) > 1:
            cs = ax.contour(gx, gy, gz, levels=levels, colors="#07131d", linewidths=0.7)
            ax.clabel(cs, inline=True, fontsize=7, fmt="%.1f")
        ax.scatter(clean[lon_col], clean[lat_col], c="white", s=8, alpha=0.7)
        cbar = fig.colorbar(im, ax=ax)
        cbar.ax.yaxis.set_tick_params(color="#e6f1f5")
        plt.setp(plt.getp(cbar.ax.axes, "yticklabels"), color="#e6f1f5")
        ax.tick_params(colors="#e6f1f5")
        ax.set_xlabel("Longitude")
        ax.set_ylabel("Latitude")
        ax.xaxis.label.set_color("#e6f1f5")
        ax.yaxis.label.set_color("#e6f1f5")
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    st.dataframe(df.head(15), use_container_width=True)