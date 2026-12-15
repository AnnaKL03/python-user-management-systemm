
import gradio as gr


class AdminWindow:

    def __init__(self, user):
        self.user = user

    def create_interface(self):

        with gr.Column() as interface:

            gr.Markdown(
                "# Панель администратора"
            )

            gr.Markdown("---")

            gr.Markdown(
                f"**Логин:** {self.user['login']}"
            )

            gr.Markdown(
                "**Роль:** Администратор"
            )

        return interface
