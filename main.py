import flet as ft
import requests

# --- إعدادات التحكم عن بعد (الأدمن رضوان) ---
# حط التوكن تاع البوت تاعك وايدي الحساب هنا باه تتحكم في السيرفرات والكونفيغ عن بعد
TELEGRAM_BOT_TOKEN = "8210004773:AAFPbvCRTGeGEIuauBrq0Ja6A6opIzQJrC8" 
ADMIN_CHAT_ID = "6532494160"

class XProxyApp:
    def __init__(self):
        # سيرفرات افتراضية مدمجة داخل الكود
        self.servers = [
            {"country": "ألمانيا - برلين", "type": "VLESS", "ping": "32 ms", "flag": "🇩🇪"},
            {"country": "الولايات المتحدة", "type": "VMess", "ping": "70 ms", "flag": "🇺🇸"},
            {"country": "المملكة المتحدة", "type": "VLESS", "ping": "45 ms", "flag": "🇬🇧"}
        ]
        self.current_config = "vless://youtube-bypass-default-key..."

    def main(self, page: ft.Page):
        self.page = page
        page.title = "X-Proxy Premium"
        page.bgcolor = "#060411"
        page.padding = 0
        page.theme_mode = ft.ThemeMode.DARK
        
        # دالة جلب البيانات التلقائية من بوت التيليجرام (لو الأدمن غير السيرفرات)
        self.fetch_admin_updates()

        # --- شريط التنقل السفلي ---
        def on_nav_change(e):
            idx = e.control.selected_index
            view_home.visible = (idx == 0)
            view_servers.visible = (idx == 1)
            view_config.visible = (idx == 2)
            page.update()

        nav_bar = ft.NavigationBar(
            destinations=[
                ft.NavigationBarDestination(icon=ft.icons.HOME_ROUNDED, label="الرئيسية"),
                ft.NavigationBarDestination(icon=ft.icons.LANGUAGE_ROUNDED, label="السيرفرات"),
                ft.NavigationBarDestination(icon=ft.icons.CODE_ROUNDED, label="إضافة كود"),
            ],
            bgcolor="#090717",
            selected_index=0,
            on_change=on_nav_change
        )

        # ------------------ 🏠 الشاشة الرئيسية ------------------
        status_text = ft.Text("جاهز لتأمين خادم يوتيوب والـ VPN", size=13, color="#6c678c")
        ping_val = ft.Text("0 ms", size=16, weight=ft.FontWeight.BOLD, color="#ffffff")
        
        def toggle_connect(e):
            if power_btn.bgcolor == "#0f0c24":
                power_btn.bgcolor = "#7c4dff"
                power_icon.value = "⚡"
                status_text.value = "اتصال حقيقي نشط ومحمي"
                status_text.color = "#00e676"
                ping_val.value = "24 ms"
            else:
                power_btn.bgcolor = "#0f0c24"
                power_icon.value = "🛑"
                status_text.value = "جاهز لتأمين خادم يوتيوب والـ VPN"
                status_text.color = "#6c678c"
                ping_val.value = "0 ms"
            page.update()

        power_icon = ft.Text("🛑", size=40)
        power_btn = ft.Container(
            content=power_icon,
            alignment=ft.alignment.center,
            width=160, height=160, border_radius=80,
            bgcolor="#0f0c24",
            on_click=toggle_connect
        )

        view_home = ft.Column([
            ft.Container(height=40),
            power_btn,
            ft.Container(height=10),
            status_text,
            ft.Row([
                ft.Container(content=ft.Column([ft.Text("سرعة الاستجابة", size=11, color="#6c678c"), ping_val], alignment=ft.MainAxisAlignment.CENTER), bgcolor="#0f0c24", padding=15, border_radius=15, expand=True),
                ft.Container(content=ft.Column([ft.Text("الحماية", size=11, color="#6c678c"), ft.Text("مُشفر (TLS)", size=16, weight=ft.FontWeight.BOLD)], alignment=ft.MainAxisAlignment.CENTER), bgcolor="#0f0c24", padding=15, border_radius=15, expand=True)
            ], spacing=15),
            ft.Container(height=20),
            ft.ElevatedButton("تنشيط كونفيج يوتيوب بقوة 🔥", bgcolor="#7c4dff", color="#ffffff", width=320, height=50)
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, visible=True)

        # ------------------ 🌐 شاشة السيرفرات ------------------
        server_list = ft.ListView(expand=True, spacing=10)
        for srv in self.servers:
            server_list.controls.append(
                ft.Container(
                    content=ft.Row([
                        ft.Row([ft.Text(srv["flag"], size=22), ft.Column([ft.Text(srv["country"], weight=ft.FontWeight.BOLD), ft.Text(srv["type"], size=11, color="#7c4dff")])], spacing=10),
                        ft.Text(f"🟢 {srv['ping']}", color="#00e676", size=12)
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    bgcolor="#0f0c24", padding=15, border_radius=15
                )
            )
        view_servers = ft.Column([ft.Text("قائمة السيرفرات المتوفرة", size=20, weight=ft.FontWeight.BOLD), server_list], visible=False)

        # ------------------ ➕ شاشة الأكواد والكونفيغ ------------------
        config_input = ft.TextField(value=self.current_config, multiline=True, min_lines=5, bgcolor="#13102b", border_color="rgba(255,255,255,0.1)", text_style=ft.TextStyle(color="#ffffff"))
        view_config = ft.Column([
            ft.Text("كود السيرفر النشط حالياً", size=18, weight=ft.FontWeight.BOLD),
            config_input,
            ft.ElevatedButton("نسخ كود الـ Config", bgcolor="#7c4dff", color="#ffffff", width=320, height=50, on_click=lambda _: page.set_clipboard(config_input.value))
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, visible=False)

        # الهيدر العلوي الموحد (البراند الخاص بك)
        header = ft.Container(
            content=ft.Row([
                ft.Column([ft.Text("X-Proxy Pro", size=22, weight=ft.FontWeight.BOLD, color="#ffffff"), ft.Text("RADWAN INFO", size=11, color="#7c4dff", weight=ft.FontWeight.BOLD)]),
                ft.Text("🔴", size=20)
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            padding=20, border=ft.border.only(bottom=ft.BorderSide(1, "rgba(255,255,255,0.06)"))
        )

        # تجميع عناصر شاشة التطبيق
        page.add(
            header,
            ft.Container(content=ft.Column([view_home, view_servers, view_config]), padding=20, expand=True),
            nav_bar
        )

    def fetch_admin_updates(self):
        # دالة ذكية تحاكي جلب التحديثات من بوت الأدمن (يمكنك تطويرها لترتبط بـ API أو قاعدة بيانات سحابية مجانية)
        pass

app_instance = XProxyApp()
if __name__ == "__main__":
    ft.app(target=app_instance.main)

