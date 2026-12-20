"""Ilyosbek Valixonovning bir sahifali Streamlit portfoliosi."""

from base64 import b64encode
from pathlib import Path

import streamlit as st
from PIL import Image, ImageDraw, ImageOps

import content

ASSETS = Path(__file__).parent / "assets"


@st.cache_data
def avatar(dark: bool) -> Image.Image:
    """Avvalgi saytdagi ko‘k doira, bezak va portretni birga ko‘rsatadi."""
    frame = Image.new("RGBA", (900, 900))
    ImageDraw.Draw(frame).ellipse((63, 144, 837, 918), fill="#2956ff")
    with Image.open(ASSETS / "sketch.png") as sketch:
        ink = Image.new("RGBA", frame.size, "#f5f7fc" if dark else "#101115")
        ink.putalpha(sketch.getchannel("A"))
        frame.alpha_composite(ink)
    with Image.open(ASSETS / "ilyosbek.png") as photo:
        portrait = ImageOps.contain(photo.convert("RGBA"), (872, 872))
        frame.alpha_composite(portrait, ((900 - portrait.width) // 2, 900 - portrait.height))
    return frame


def profile(portrait: Image.Image):
    """Tor ekranda ism va havolalar portret ostiga tushadi."""
    with st.container(
        horizontal=True, horizontal_alignment="center", vertical_alignment="center", gap=24
    ):
        st.image(portrait, width=244, alt=content.NAME)
        with st.container(width=390, gap=12):
            st.title(f"{content.NAME}:primary[.]", anchor=False)
            st.markdown(f":gray[{content.INTRO}]")
            with st.container(horizontal=True, gap=10):
                for label, image, url in content.SOCIALS:
                    icon = icon_url(image)
                    st.markdown(
                        f'[![{label}]({icon})]({url} "{label}")',
                        width="content",
                    )


def icon_url(filename):
    """Mahalliy belgini Streamlit Markdown havolasiga joylaydi."""
    path = ASSETS / filename
    if path.suffix == ".png":
        return "data:image/png;base64," + b64encode(path.read_bytes()).decode("ascii")
    svg = path.read_text(encoding="utf-8")
    if st.context.theme.type == "dark":
        svg = svg.replace("#101115", "#f5f7fc").replace("#ffffff", "#101114")
        svg = svg.replace("#dce0e8", "#393d49").replace("#2554ff", "#87a6ff")
        svg = svg.replace("#e5edff", "#253457")
    return "data:image/svg+xml;base64," + b64encode(svg.encode()).decode("ascii")


def timeline(items):
    """Bo‘lim yozuvlarini berilgan tartibda ko‘rsatadi."""
    with st.container(gap=None):
        for index, item in enumerate(items):
            date, details = st.columns([1.55, 8.45], divider=True, gap=12)
            date.markdown(f":small[:gray[{item['date']}]] :primary[●]", text_alignment="right")
            with details.container(gap=None):
                with st.container(horizontal=True, gap=14):
                    with st.container(width=66, horizontal_alignment="center"):
                        st.markdown(f"![{item['name']}]({icon_url(item['icon'])})", width=54)
                    with st.container(width="stretch"):
                        name = item["name"]
                        label = f"[{name}]({item['url']})" if item.get("url") else f":primary[{name}]"
                        st.markdown(f"{label}  \n{item['direction']}")
                        if item.get("technologies"):
                            st.markdown(f":gray[Texnologiyalar: {', '.join(item['technologies'])}]")
                        if item.get("topics"):
                            st.markdown(f":gray[Asosiy fanlar: {', '.join(item['topics'])}]")
                if index + 1 < len(items):
                    st.space(21)


def section(name):
    st.header(f"{name}:primary[.]", anchor=False)


def projects():
    section("Amaliy loyihalar")
    for project in content.PROJECTS:
        logo, details = st.columns([1, 6], gap=20)
        logo.image(
            ASSETS / project["image"], width=130, alt=project["name"], link=project["url"]
        )
        with details.container(gap=8):
            st.markdown(f"**{project['name']}** · :gray[{project['period']}]")
            st.markdown(project["description"])
            st.markdown(project["role"])
            st.markdown(f"[{project['link_text']}]({project['url']})")


def skills():
    section("Ko‘nikmalar")
    for category, tools in content.SKILLS.items():
        st.markdown(f"**{category}**  \n{', '.join(tools)}")


def certificates():
    section("Sertifikatlar")
    for date, title, issuer, url in content.CERTIFICATES:
        issued, certificate = st.columns([1, 4], gap=8)
        issued.markdown(f":gray[{date}]")
        certificate.markdown(f"[{title}]({url})  \n:gray[{issuer}]")


portrait = avatar(st.context.theme.type == "dark")
st.set_page_config(
    page_title=f"{content.NAME} — Ma’lumotlar tahlili va sun’iy intellekt",
    page_icon=portrait.resize((64, 64)),
    layout="wide",
)

with st.container(horizontal_alignment="center"):
    with st.container(width=970, gap=14):
        profile(portrait)
        st.divider(gap=10)
        section("Ta’lim")
        timeline(content.EDUCATION)
        section("Ish tajribasi")
        timeline(content.EXPERIENCE)
        section("Yutuqlar")
        timeline(content.ACHIEVEMENTS)
        projects()
        skills()
        certificates()
