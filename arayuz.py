import flet as ft
import requests


def main(page: ft.Page):
    page.title = "Çilek ERP v3.9 - Kararlı Sürüm"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    page.window.width = 1000
    page.window.height = 800

    # --- 1. VERİ FONKSİYONLARI ---
    def hasat_listele():
        try:
            res = requests.get("http://127.0.0.1:8000/hasatlar")
            veriler = res.json().get("hasat_kayitlari", [])
            hasat_tablosu.rows.clear()
            for h in veriler:
                hasat_tablosu.rows.append(ft.DataRow(cells=[
                    ft.DataCell(ft.Text(str(h["dikim_id"]))),
                    ft.DataCell(ft.Text(f"{h['miktar']} kg")),
                    ft.DataCell(ft.Text(h["kalite"]))
                ]))
            page.update()
        except:
            print("Hasat verisi çekilemedi!")

    def stok_listele():
        try:
            res = requests.get("http://127.0.0.1:8000/stoklar")
            veriler = res.json().get("stok_kayitlari", [])
            stok_tablosu.rows.clear()
            for s in veriler:
                stok_tablosu.rows.append(ft.DataRow(cells=[
                    ft.DataCell(ft.Text(s["malzeme_adi"])),
                    ft.DataCell(ft.Text(str(s["miktar"]))),
                    ft.DataCell(ft.Text(s["birim"]))
                ]))
            page.update()
        except:
            print("Stok verisi çekilemedi!")

    # --- 2. KAYIT FONKSİYONLARI ---
    def hasat_kaydet_click(e):
        if h_dikim.value and h_miktar.value:
            payload = {"dikim_id": int(h_dikim.value), "miktar": float(h_miktar.value), "kalite": h_kalite.value}
            requests.post("http://127.0.0.1:8000/hasat-ekle", json=payload)
            h_dikim.value = "";
            h_miktar.value = ""
            hasat_listele()

    def stok_kaydet_click(e):
        if s_ad.value and s_miktar.value:
            payload = {"malzeme_adi": s_ad.value, "miktar": float(s_miktar.value), "birim": s_birim.value}
            requests.post("http://127.0.0.1:8000/stok-ekle", json=payload)
            s_ad.value = "";
            s_miktar.value = ""
            stok_listele()

    # --- 3. TASARIM ELEMANLARI ---
    hasat_tablosu = ft.DataTable(
        columns=[ft.DataColumn(ft.Text("Dikim")), ft.DataColumn(ft.Text("Miktar")), ft.DataColumn(ft.Text("Kalite"))])
    stok_tablosu = ft.DataTable(
        columns=[ft.DataColumn(ft.Text("Malzeme")), ft.DataColumn(ft.Text("Miktar")), ft.DataColumn(ft.Text("Birim"))])

    h_dikim, h_miktar = ft.TextField(label="Dikim No", width=120), ft.TextField(label="Miktar", width=120)
    h_kalite = ft.Dropdown(label="Kalite", width=150,
                           options=[ft.dropdown.Option("1. Sinif"), ft.dropdown.Option("Reçellik")], value="1. Sinif")

    s_ad, s_miktar = ft.TextField(label="Malzeme Adı", width=200), ft.TextField(label="Miktar", width=120)
    s_birim = ft.Dropdown(label="Birim", width=120, options=[ft.dropdown.Option("Kg"), ft.dropdown.Option("Litre")],
                          value="Kg")

    # --- 4. GÖRÜNÜM KONTEYNERLARI ---
    hasat_ekrani = ft.Column([
        ft.Text("🍓 HASAT YÖNETİMİ", size=22, weight="bold"),
        ft.Row([h_dikim, h_miktar, h_kalite, ft.ElevatedButton("Hasat Ekle", on_click=hasat_kaydet_click)]),
        hasat_tablosu
    ], visible=True)

    stok_ekrani = ft.Column([
        ft.Text("📦 STOK YÖNETİMİ", size=22, weight="bold"),
        ft.Row([s_ad, s_miktar, s_birim, ft.ElevatedButton("Stok Ekle", on_click=stok_kaydet_click)]),
        stok_tablosu
    ], visible=False)

    # --- 5. ÜST MENÜ (DATA PARAMETRESİYLE KESİN ÇÖZÜM) ---
    def sekme_degistir(e):
        # e.control.text yerine e.control.data kullanarak hatayı engelledik
        secilen = e.control.data
        hasat_ekrani.visible = (secilen == "hasat")
        stok_ekrani.visible = (secilen == "stok")

        if secilen == "hasat":
            hasat_listele()
        else:
            stok_listele()
        page.update()

    menu_cubugu = ft.Row([
        ft.ElevatedButton("HASAT BÖLÜMÜ", icon="agriculture", data="hasat", on_click=sekme_degistir),
        ft.ElevatedButton("STOK BÖLÜMÜ", icon="inventory", data="stok", on_click=sekme_degistir),
    ], alignment=ft.MainAxisAlignment.CENTER)

    page.add(menu_cubugu, ft.Divider(), hasat_ekrani, stok_ekrani)
    hasat_listele()


if __name__ == "__main__":
    ft.app(target=main)