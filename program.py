import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import io
import base64

# Konfiguracja strony Streamlit
st.set_page_config(page_title="Kreator Świętego Mikołaja", page_icon="🎅", layout="centered")

# Inicjalizacja stanu przycisku w pamięci sesji
if "bad_apple_aktywny" not in st.session_state:
    st.session_state.bad_apple_aktywny = False

def narysuj_mikolaja(
    kolor_stroju='#d62828', 
    kolor_tla='#0b1d3a', 
    kolor_worka='#8d5524', 
    nakrycie_glowy='Czapka Mikołaja',
    pojazd='Brak (na ziemi)',
    skala_brzucha=1.0,
    skala_worka=1.0,
    ilosc_sniegu=120
):
    # --- 1. ZMIENNE KONFIGURACYJNE ---
    szerokosc_ekranu = 10
    wysokosc_ekranu = 10
    
    kolor_sniegu = '#f0f8ff'
    kolor_skory = '#ffcdb2'
    kolor_paska = '#1d1e2c'
    kolor_klamry = '#fcbf49'

    # --- 2. INICJALIZACJA PŁÓTNA I TŁA ---
    fig, ax = plt.subplots(figsize=(8, 8))
    # Usuwamy całkowicie marginesy wokół wykresu, aby idealnie dopasować współrzędne wideo
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set_xlim(0, szerokosc_ekranu)
    ax.set_ylim(0, wysokosc_ekranu)
    ax.set_aspect('equal')
    ax.axis('off')

    # Tło: Nocne niebo i ziemia
    niebo = patches.Rectangle((0, 0), szerokosc_ekranu, wysokosc_ekranu, facecolor=kolor_tla, zorder=1)
    ziemia = patches.Rectangle((0, 0), szerokosc_ekranu, 2.2, facecolor=kolor_sniegu, zorder=2)
    ax.add_patch(niebo)
    ax.add_patch(ziemia)

    # Księżyc w tle (środek w punkcie x=8.2, y=8.2, promień r=0.85)
    ksiezyc = patches.Circle((8.2, 8.2), 0.85, facecolor='#fefae0', alpha=0.95, zorder=2)
    ax.add_patch(ksiezyc)

    # --- 3. RYSOWANIE CHOINEK W TLE ---
    pozycje_choinek = [1.3, 8.7]
    
    for x_choinki in pozycje_choinek:
        pien = patches.Rectangle((x_choinki - 0.15, 2.0), 0.3, 0.6, facecolor='#582f0e', zorder=3)
        ax.add_patch(pien)
        
        for poziom in range(3):
            y_start = 2.5 + poziom * 0.7
            szerokosc_galezi = 1.2 - poziom * 0.25
            punkty_trojkata = [
                [x_choinki - szerokosc_galezi, y_start],
                [x_choinki + szerokosc_galezi, y_start],
                [x_choinki, y_start + 1.1]
            ]
            choinka = patches.Polygon(punkty_trojkata, facecolor='#2d6a4f', zorder=4)
            ax.add_patch(choinka)
            
            if poziom == 2:
                gwiazdka = patches.RegularPolygon((x_choinki, y_start + 1.15), numVertices=5, radius=0.2, facecolor=kolor_klamry, zorder=5)
                ax.add_patch(gwiazdka)

    # --- 4. POJAZD I PRZESUNIĘCIE POSTACI ---
    if pojazd == 'Sanie':
        dy = 0.75
        srodek_x = 5.4
        
        ploza = patches.Rectangle((2.2, 2.05), 5.6, 0.12, facecolor=kolor_klamry, zorder=6)
        przod_plozy = patches.Arc((7.8, 2.45), 0.8, 0.8, angle=0, theta1=270, theta2=90, color=kolor_klamry, lw=4, zorder=6)
        wspornik1 = patches.Rectangle((3.2, 2.15), 0.12, 0.5, facecolor=kolor_klamry, zorder=6)
        wspornik2 = patches.Rectangle((6.5, 2.15), 0.12, 0.5, facecolor=kolor_klamry, zorder=6)
        ax.add_patch(ploza)
        ax.add_patch(przod_plozy)
        ax.add_patch(wspornik1)
        ax.add_patch(wspornik2)
        
        punkty_san = [
            [2.1, 3.6], [3.2, 3.6], [3.6, 3.1], [6.4, 3.1],
            [7.3, 3.5], [6.9, 2.55], [2.6, 2.55]
        ]
        korpus_san = patches.Polygon(punkty_san, closed=True, facecolor=kolor_stroju, edgecolor='#1d1e2c', lw=2, zorder=10)
        ozdoba_san = patches.Rectangle((2.6, 2.75), 4.3, 0.12, facecolor=kolor_klamry, zorder=11)
        ax.add_patch(korpus_san)
        ax.add_patch(ozdoba_san)

    elif pojazd == 'Renifer':
        dy = 1.45
        srodek_x = 4.6
        kolor_renifera = '#7f4f24'
        kolor_kopyt = '#2b2d42'
        
        for x_nogi in [3.5, 4.0, 5.4, 5.9]:
            noga = patches.Rectangle((x_nogi, 2.0), 0.25, 1.3, facecolor=kolor_renifera, zorder=5)
            kopyto = patches.Rectangle((x_nogi, 2.0), 0.25, 0.2, facecolor=kolor_kopyt, zorder=6)
            ax.add_patch(noga)
            ax.add_patch(kopyto)
            
        tulow_ren = patches.Ellipse((4.8, 3.5), width=3.1, height=1.25, facecolor=kolor_renifera, zorder=6)
        ogonek = patches.Circle((3.2, 3.8), 0.2, facecolor='#f0f8ff', zorder=6)
        ax.add_patch(tulow_ren)
        ax.add_patch(ogonek)
        
        szyja = patches.Polygon([[5.7, 3.6], [6.4, 3.6], [6.8, 4.9], [6.1, 4.9]], facecolor=kolor_renifera, zorder=7)
        glowa_ren = patches.Ellipse((6.6, 4.95), width=1.15, height=0.75, angle=-10, facecolor=kolor_renifera, zorder=8)
        nos_rudolfa = patches.Circle((7.15, 4.9), 0.16, facecolor='#e63946', zorder=9)
        oko_ren = patches.Circle((6.55, 5.1), 0.07, facecolor='#000000', zorder=9)
        ax.add_patch(szyja)
        ax.add_patch(glowa_ren)
        ax.add_patch(nos_rudolfa)
        ax.add_patch(oko_ren)
        
        rog1 = patches.Rectangle((6.3, 5.25), 0.1, 0.85, angle=15, facecolor='#432818', zorder=7)
        rog2 = patches.Rectangle((6.2, 5.65), 0.08, 0.4, angle=-30, facecolor='#432818', zorder=7)
        ax.add_patch(rog1)
        ax.add_patch(rog2)
        
        derka = patches.Rectangle((4.1, 3.85), 1.1, 0.35, facecolor=kolor_stroju, edgecolor=kolor_klamry, lw=2, zorder=7)
        ax.add_patch(derka)

    else:
        dy = 0.0
        srodek_x = 5.2

    # --- 5. WOREK PREZENTÓW ---
    worek_szer = 2.2 * skala_worka
    worek_wys = 2.8 * skala_worka
    
    if pojazd == 'Sanie':
        worek_x = 2.9
        worek_y = 2.7 + (worek_wys * 0.43)
        worek_zorder = 9
    elif pojazd == 'Renifer':
        worek_x = 3.5
        worek_y = 3.8 + (worek_wys * 0.35)
        worek_zorder = 6
    else:
        worek_x = 3.2 - (skala_worka - 1.0) * 0.4
        worek_y = 2.0 + (worek_wys * 0.43)
        worek_zorder = 5

    worek = patches.Ellipse((worek_x, worek_y), width=worek_szer, height=worek_wys, angle=15, facecolor=kolor_worka, edgecolor='#3d230d', lw=2, zorder=worek_zorder)
    ax.add_patch(worek)
    
    wstazka = patches.Rectangle((worek_x - 0.5 * skala_worka, worek_y + worek_wys * 0.35), 0.8 * skala_worka, 0.15, angle=15, facecolor=kolor_stroju, zorder=worek_zorder + 1)
    ax.add_patch(wstazka)

    # --- 6. ŚWIĘTY MIKOŁAJ ---
    promien_brzucha = 1.55 * skala_brzucha

    if pojazd == 'Brak (na ziemi)':
        lewy_but = patches.Ellipse((srodek_x - 0.7, 2.0 + dy), 0.9, 0.5, facecolor=kolor_paska, zorder=6)
        prawy_but = patches.Ellipse((srodek_x + 0.7, 2.0 + dy), 0.9, 0.5, facecolor=kolor_paska, zorder=6)
        ax.add_patch(lewy_but)
        ax.add_patch(prawy_but)

        lewa_noga = patches.Rectangle((srodek_x - 0.9, 2.1 + dy), 0.6, 1.0, facecolor=kolor_stroju, zorder=6)
        prawa_noga = patches.Rectangle((srodek_x + 0.3, 2.1 + dy), 0.6, 1.0, facecolor=kolor_stroju, zorder=6)
        ax.add_patch(lewa_noga)
        ax.add_patch(prawa_noga)
    elif pojazd == 'Renifer':
        noga_bok = patches.Rectangle((srodek_x - 0.2, 2.9), 0.55, 0.95, facecolor=kolor_stroju, zorder=8)
        but_bok = patches.Ellipse((srodek_x + 0.15, 2.85), 0.8, 0.4, facecolor=kolor_paska, zorder=9)
        ax.add_patch(noga_bok)
        ax.add_patch(but_bok)

    przesuniecie_rak = promien_brzucha - 0.05
    lewa_reka = patches.Ellipse((srodek_x - przesuniecie_rak, 4.3 + dy), 1.4, 0.6, angle=35, facecolor=kolor_stroju, zorder=6)
    prawa_reka = patches.Ellipse((srodek_x + przesuniecie_rak, 4.3 + dy), 1.4, 0.6, angle=-35, facecolor=kolor_stroju, zorder=6)
    ax.add_patch(lewa_reka)
    ax.add_patch(prawa_reka)
    
    lewa_dlon = patches.Circle((srodek_x - przesuniecie_rak - 0.5, 3.9 + dy), 0.3, facecolor='#ffffff', zorder=7)
    prawa_dlon = patches.Circle((srodek_x + przesuniecie_rak + 0.5, 3.9 + dy), 0.3, facecolor='#ffffff', zorder=7)
    ax.add_patch(lewa_dlon)
    ax.add_patch(prawa_dlon)

    brzuch = patches.Circle((srodek_x, 4.0 + dy), promien_brzucha, facecolor=kolor_stroju, zorder=7)
    ax.add_patch(brzuch)

    szerokosc_obszycia = promien_brzucha * 1.75
    obszycie_dol = patches.Rectangle((srodek_x - szerokosc_obszycia / 2, 2.6 + dy), szerokosc_obszycia, 0.35, facecolor='#ffffff', zorder=8)
    ax.add_patch(obszycie_dol)

    szerokosc_paska = promien_brzucha * 1.96
    pasek = patches.Rectangle((srodek_x - szerokosc_paska / 2, 3.7 + dy), szerokosc_paska, 0.35, facecolor=kolor_paska, zorder=8)
    klamra = patches.Rectangle((srodek_x - 0.3, 3.65 + dy), 0.6, 0.45, facecolor='none', edgecolor=kolor_klamry, linewidth=4, zorder=9)
    ax.add_patch(pasek)
    ax.add_patch(klamra)

    glowa = patches.Circle((srodek_x, 5.8 + dy), 0.85, facecolor=kolor_skory, zorder=8)
    ax.add_patch(glowa)

    punkty_brody = [
        [srodek_x - 0.85, 5.7 + dy],
        [srodek_x + 0.85, 5.7 + dy],
        [srodek_x, 4.1 + dy]
    ]
    broda = patches.Polygon(punkty_brody, closed=True, facecolor='#ffffff', edgecolor='#e0e0e0', lw=1, zorder=9)
    ax.add_patch(broda)

    oko_lewe = patches.Circle((srodek_x - 0.3, 6.0 + dy), 0.08, facecolor='#000000', zorder=10)
    oko_prawe = patches.Circle((srodek_x + 0.3, 6.0 + dy), 0.08, facecolor='#000000', zorder=10)
    nos = patches.Circle((srodek_x, 5.75 + dy), 0.14, facecolor='#e63946', zorder=11)
    ax.add_patch(oko_lewe)
    ax.add_patch(oko_prawe)
    ax.add_patch(nos)

    was_lewy = patches.Ellipse((srodek_x - 0.3, 5.55 + dy), 0.6, 0.25, angle=15, facecolor='#ffffff', edgecolor='#e0e0e0', zorder=10)
    was_prawy = patches.Ellipse((srodek_x + 0.3, 5.55 + dy), 0.6, 0.25, angle=-15, facecolor='#ffffff', edgecolor='#e0e0e0', zorder=10)
    ax.add_patch(was_lewy)
    ax.add_patch(was_prawy)

    # --- 7. WYBÓR NAKRYCIA GŁOWY ---
    if nakrycie_glowy == 'Czapka Mikołaja':
        punkty_czapki = [
            [srodek_x - 0.85, 6.3 + dy],
            [srodek_x + 0.85, 6.3 + dy],
            [srodek_x + 0.4, 7.8 + dy]
        ]
        czapka = patches.Polygon(punkty_czapki, facecolor=kolor_stroju, zorder=9)
        otok_czapki = patches.FancyBboxPatch((srodek_x - 0.9, 6.2 + dy), 1.8, 0.3, boxstyle="round,pad=0.05", facecolor='#ffffff', edgecolor='none', zorder=10)
        pompon = patches.Circle((srodek_x + 0.4, 7.8 + dy), 0.25, facecolor='#ffffff', zorder=10)
        ax.add_patch(czapka)
        ax.add_patch(otok_czapki)
        ax.add_patch(pompon)

    elif nakrycie_glowy == 'Cylinder':
        rondo = patches.Ellipse((srodek_x, 6.45 + dy), width=2.2, height=0.35, facecolor='#1d1e2c', zorder=9)
        korpus = patches.Rectangle((srodek_x - 0.65, 6.45 + dy), 1.3, 1.3, facecolor='#1d1e2c', zorder=9)
        wstazka_cyl = patches.Rectangle((srodek_x - 0.65, 6.55 + dy), 1.3, 0.22, facecolor=kolor_stroju, zorder=10)
        ax.add_patch(rondo)
        ax.add_patch(korpus)
        ax.add_patch(wstazka_cyl)

    elif nakrycie_glowy == 'Złota Korona':
        punkty_korony = [
            [srodek_x - 0.75, 6.35 + dy],
            [srodek_x + 0.75, 6.35 + dy],
            [srodek_x + 0.85, 7.3 + dy],
            [srodek_x + 0.4, 6.8 + dy],
            [srodek_x, 7.5 + dy],
            [srodek_x - 0.4, 6.8 + dy],
            [srodek_x - 0.85, 7.3 + dy]
        ]
        korona = patches.Polygon(punkty_korony, facecolor=kolor_klamry, edgecolor='#d4a373', lw=1.5, zorder=9)
        ax.add_patch(korona)
        for x_klejnot, y_klejnot in [(srodek_x - 0.85, 7.3 + dy), (srodek_x, 7.5 + dy), (srodek_x + 0.85, 7.3 + dy)]:
            klejnot = patches.Circle((x_klejnot, y_klejnot), 0.1, facecolor=kolor_stroju, zorder=10)
            ax.add_patch(klejnot)

    elif nakrycie_glowy == 'Czapka z pomponem (Zimowa)':
        kopula = patches.Wedge((srodek_x, 6.3 + dy), 0.88, 0, 180, facecolor=kolor_stroju, zorder=9)
        pasek_czapki = patches.Rectangle((srodek_x - 0.88, 6.25 + dy), 1.76, 0.28, facecolor='#ffffff', edgecolor='#e0e0e0', zorder=10)
        pompon_zimowy = patches.Circle((srodek_x, 7.25 + dy), 0.25, facecolor='#ffffff', zorder=10)
        ax.add_patch(kopula)
        ax.add_patch(pasek_czapki)
        ax.add_patch(pompon_zimowy)

    elif nakrycie_glowy == 'Rogi Renifera':
        opaska = patches.Arc((srodek_x, 6.1 + dy), 1.7, 1.1, angle=0, theta1=0, theta2=180, color=kolor_stroju, lw=6, zorder=9)
        ax.add_patch(opaska)
        for strona in [-1, 1]:
            rog_glowny = patches.Rectangle((srodek_x + strona * 0.45 - 0.06, 6.55 + dy), 0.12, 1.0, angle=-strona * 15, facecolor='#6f4e37', zorder=8)
            galazka = patches.Rectangle((srodek_x + strona * 0.52 - 0.04, 6.95 + dy), 0.08, 0.45, angle=strona * 35, facecolor='#6f4e37', zorder=8)
            ax.add_patch(rog_glowny)
            ax.add_patch(galazka)

    # --- 8. PADAIĄCY ŚNIEG ---
    np.random.seed(42)
    
    for i in range(ilosc_sniegu):
        x_snieg = np.random.uniform(0, szerokosc_ekranu)
        y_snieg = np.random.uniform(0, wysokosc_ekranu)
        
        if y_snieg > 2.2:
            promien = np.random.uniform(0.03, 0.08)
            przezroczystosc = np.random.uniform(0.5, 0.95)
        else:
            promien = 0.03
            przezroczystosc = 0.4
            
        platek = patches.Circle((x_snieg, y_snieg), promien, facecolor='#ffffff', alpha=przezroczystosc, zorder=12)
        ax.add_patch(platek)

    # Zapisujemy obraz do bufora pamięci (PNG), aby nałożyć na niego warstwę HTML z wideo księżyca
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150)
    plt.close(fig)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("utf-8")


# --- 9. INTERFEJS STREAMLIT ---
st.title("🎅 Kreator Świętego Mikołaja")

# Panel boczny z kontrolkami
st.sidebar.header("🎨 Kolory")
col1, col2, col3 = st.sidebar.columns(3)
with col1:
    kolor_stroju = st.color_picker("Strój", "#d62828")
with col2:
    kolor_tla = st.color_picker("Tło", "#0b1d3a")
with col3:
    kolor_worka = st.color_picker("Worek", "#8d5524")

st.sidebar.header("🎩 Wyposażenie")
nakrycie_glowy = st.sidebar.selectbox(
    "Nakrycie głowy:",
    ['Czapka Mikołaja', 'Cylinder', 'Złota Korona', 'Czapka z pomponem (Zimowa)', 'Rogi Renifera']
)

pojazd = st.sidebar.selectbox(
    "Środek transportu:",
    ['Brak (na ziemi)', 'Sanie', 'Renifer']
)

st.sidebar.header("📏 Proporcje i pogoda")
skala_brzucha = st.sidebar.slider("Rozmiar brzucha:", min_value=0.7, max_value=1.4, value=1.0, step=0.05)
skala_worka = st.sidebar.slider("Rozmiar worka:", min_value=0.5, max_value=1.6, value=1.0, step=0.05)
ilosc_sniegu = st.sidebar.slider("Ilość śniegu:", min_value=0, max_value=500, value=120, step=10)

st.sidebar.header("🍎 Easter Egg (Księżyc)")
etykieta_przycisku = "⏹️ Wyłącz Bad Apple na księżycu" if st.session_state.bad_apple_aktywny else "▶️ Włącz Bad Apple na księżycu"
if st.sidebar.button(etykieta_przycisku, use_container_width=True):
    st.session_state.bad_apple_aktywny = not st.session_state.bad_apple_aktywny
    st.rerun()

# Generowanie zakodowanego obrazu sceny
obraz_base64 = narysuj_mikolaja(
    kolor_stroju=kolor_stroju,
    kolor_tla=kolor_tla,
    kolor_worka=kolor_worka,
    nakrycie_glowy=nakrycie_glowy,
    pojazd=pojazd,
    skala_brzucha=skala_brzucha,
    skala_worka=skala_worka,
    ilosc_sniegu=ilosc_sniegu
)

# Bezpośredni strumień wideo Bad Apple!! (wyciszony, zapętlony)
bad_apple_url = "https://ia800908.us.archive.org/20/items/TouhouBadApple/Touhou%20-%20Bad%20Apple.mp4"

# Współrzędne księżyca na wykresie 10x10: środek (8.2, 8.2), promień 0.85 -> w procentach od góry i od lewej:
# Od lewej: (8.2 - 0.85) / 10 = 73.5%
# Od góry:  (10 - (8.2 + 0.85)) / 10 = 9.5%
# Średnica: (2 * 0.85) / 10 = 17.0%
warstwa_wideo = ""
if st.session_state.bad_apple_aktywny:
    warstwa_wideo = f"""
    <div style="
        position: absolute;
        left: 73.5%;
        top: 9.5%;
        width: 17.0%;
        height: 17.0%;
        border-radius: 50%;
        overflow: hidden;
        opacity: 0.20;
        mix-blend-mode: multiply;
        pointer-events: none;
        box-shadow: inset 0 0 8px rgba(0,0,0,0.4);
    ">
        <video autoplay loop muted playsinline style="
            width: 100%;
            height: 100%;
            object-fit: cover;
            filter: contrast(140%) grayscale(100%);
        ">
            <source src="{bad_apple_url}" type="video/mp4">
        </video>
    </div>
    """

# Wyświetlamy całą scenę w responsywnym kontenerze HTML
html_scena = f"""
<div style="position: relative; width: 100%; max-width: 680px; margin: 0 auto; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 20px rgba(0,0,0,0.2);">
    <img src="data:image/png;base64,{obraz_base64}" style="width: 100%; display: block;" />
    {warstwa_wideo}
</div>
"""

st.markdown(html_scena, unsafe_allow_html=True)
