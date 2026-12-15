
import gradio as gr


class UserWindow:

    def __init__(self, user):
        self.user = user

    def create_interface(self):

        with gr.Column() as interface:

            gr.Markdown(
                "# Добро пожаловать!"
            )

            gr.Markdown("---")

            gr.Markdown(
                f"**Логин:** {self.user['login']}"
            )

            gr.Markdown(
                "**Роль:** Пользователь"
            )

            gr.Markdown(
                "Вы успешно вошли в систему."
            )

        return interface
