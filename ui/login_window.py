import gradio as gr
from pathlib import Path

from services.auth_service import authenticate_user
from ui.captcha_widget import CaptchaWidget


class LoginWindow:

    def __init__(self):
        self.image_path = (
            Path(__file__).resolve().parents[1]
            / "assets"
            / "captcha.jpg"
        )

    def create_interface(self):

        with gr.Blocks(title="Авторизация") as interface:

            gr.Markdown(
                "# АВТОРИЗАЦИЯ"
            )

            gr.Markdown(
                "Введите логин и пароль для входа в систему."
            )

            login = gr.Textbox(
                label="Логин",
                placeholder="Введите логин"
            )

            password = gr.Textbox(
                label="Пароль",
                type="password",
                placeholder="Введите пароль"
            )

            gr.Markdown(
                "### CAPTCHA"
            )

            gr.Markdown(
                "Соберите CAPTCHA: меняйте плитки местами."
            )

            # Изображение CAPTCHA
            captcha_image = gr.Image(
                value=str(self.image_path),
                label="Проверочный код",
                interactive=False
            )

            # Подтверждение прохождения CAPTCHA
            captcha_ok = gr.Checkbox(
                label="Я прошёл проверку CAPTCHA",
                value=False
            )

            login_button = gr.Button(
                "Войти",
                variant="primary"
            )

            status = gr.Markdown(
                "Проверка данных через PostgreSQL"
            )

            # Обработка авторизации
            login_button.click(
                fn=self.on_login,
                inputs=[
                    login,
                    password,
                    captcha_ok
                ],
                outputs=status
            )

        return interface

    def on_login(self, login, password, captcha_ok):

        login = login.strip() if login else ""

        if not login or not password:
            return "⚠️ Заполните обязательные поля: логин и пароль."

        try:

            result, user, message = authenticate_user(
                login,
                password,
                captcha_ok
            )

            if result == "SUCCESS":

                # Сохраняем информацию об успешной авторизации
                return (
                    "✅ Авторизация успешна!\n\n"
                    f"{message}\n\n"
                    "Перейдите в соответствующий интерфейс."
                )

            elif result == "BLOCKED":

                return f"🚫 Доступ заблокирован.\n\n{message}"

            elif result == "VALIDATION_ERROR":

                return f"⚠️ Ошибка проверки данных.\n\n{message}"

            else:

                return f"❌ Ошибка авторизации.\n\n{message}"

        except Exception as error:

            return (
                "❌ Не удалось выполнить авторизацию.\n\n"
                "Проверьте подключение к PostgreSQL.\n\n"
                f"Подробности: {error}"
            )
