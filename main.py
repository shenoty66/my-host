import flet as ft
import subprocess
import os

# متغيرات لحفظ السيرفر ومساره
java_process = None
jar_path = "server.jar"  # هنثبت الاسم ده عشان يبقى سهل

def main(page: ft.Page):
    global java_process
    
    page.title = "منصة Shenoty للاستضافة ☁️"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    status_text = ft.Text("الحالة: في انتظار تشغيل السيرفر 📂", size=18, color=ft.colors.YELLOW_ACCENT)

    # دالة تشغيل السيرفر
    def start_server(e):
        global java_process
        if os.path.exists(jar_path):
            status_text.value = "جاري تشغيل سيرفر ماين كرافت الحقيقي... 🚀"
            status_text.color = ft.colors.CYAN_ACCENT
            page.update()
            
            # أمر تشغيل جافا الحقيقي جوه سيرفر Render
            java_process = subprocess.Popen(
                ["java", "-Xmx1024M", "-Xms1024M", "-jar", jar_path, "nogui"],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT
            )
            
            status_text.value = "السيرفر يعمل الآن بنجاح على Render! 🟢"
            status_text.color = ft.colors.GREEN
        else:
            status_text.value = "❌ خطأ: ارفع ملف server.jar أولاً"
            status_text.color = ft.colors.RED
        page.update()

    # دالة إيقاف السيرفر
    def stop_server(e):
        global java_process
        if java_process:
            java_process.terminate()
            java_process = None
            status_text.value = "تم إيقاف السيرفر 🔴"
            status_text.color = ft.colors.RED
            page.update()

    btn_start = ft.ElevatedButton("تشغيل السيرفر", on_click=start_server, bgcolor=ft.colors.GREEN_700, color=ft.colors.WHITE)
    btn_stop = ft.ElevatedButton("إيقاف السيرفر", on_click=stop_server, bgcolor=ft.colors.RED_700, color=ft.colors.WHITE)

    page.add(
        ft.Card(
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.Text("Shenoty Cloud Hosting ☁️", size=26, weight=ft.FontWeight.BOLD),
                        ft.Divider(),
                        status_text,
                        ft.Row([btn_start, btn_stop], alignment=ft.MainAxisAlignment.CENTER),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=20
                ),
                padding=30, width=500,
            )
        )
    )

# تشغيل اللوحة كموقع ويب لـ Render
if __name__ == "__main__":
    port = int(os.getenv("PORT", 7860))
    ft.app(target=main, view=ft.AppView.WEB_BROWSER, port=port, host="0.0.0.0")