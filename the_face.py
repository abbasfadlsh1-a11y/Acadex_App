# gui.py
import ssl
import os
import flet as ft
from main_logic import AppController

# حل مشكلة شهادات SSL للاتصال بالـ API
ssl._create_default_https_context = ssl._create_unverified_context

controller = AppController()

def main(page: ft.Page):
    # Page Configuration
    page.title = "Multi-Media App"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window_width = 400
    page.window_height = 650
    page.rtl = False 
    page.padding = 30
    
    # 1. File Picker Logic
    def on_file_result(e):
        if e.files:
            file_label.value = e.files[0].name
            file_label.color = ft.Colors.GREEN_700
        else:
            file_label.value = "No file selected"
        page.update()

        file_picker = ft.FilePicker()
        file_picker.on_result = on_file_result
        page.overlay.append(file_picker)
        page.update()
    # 2. UI Components
    title = ft.Text("Add New Content", size=28, weight="bold", color=ft.Colors.BLUE_900)

    text_input = ft.TextField(
    label="Write your notes here",
    hint_text="Type something...",
    multiline=True,
    min_lines=3,
    border_radius=15,
    border_color=ft.Colors.BLUE_200,
    focused_border_color=ft.Colors.BLUE_700
)

    output_text = ft.Text("", color=ft.Colors.GREEN_ACCENT, weight="bold")

    file_label = ft.Text("No file attached yet", size=12, italic=True, color=ft.Colors.GREY_600)
    output_text = ft.Text("", color=ft.Colors.GREEN_ACCENT, weight="bold")

    # 3. Logic handling function
    def handle_execute(e):
        # التأكد من وجود نص أو ملف قبل الإرسال
        result = controller.execute_process(text_input.value, file_label.value)
        output_text.value = f"AI Response: {result}"
        page.update()

    # 4. Buttons
    execute_btn = ft.Button(
        "Run AI Logic",
        icon=ft.Icons.PLAY_ARROW,
        on_click=handle_execute,
        width=200,
        bgcolor=ft.Colors.BLUE_700,
        color=ft.Colors.WHITE
    )

    upload_btn = ft.ElevatedButton(
        "Attach File",
        icon=ft.Icons.UPLOAD_FILE,
        on_click=lambda _: print(f"FilePickerstate: {file_picker}")
    )

    # 5. Final Assembly
    page.add(
        title,
        text_input,
        upload_btn,
        file_label,
        execute_btn,
        ft.Divider(),
        output_text
    )

# Run the app
if __name__ == "__main__":
    ft.run(main)
