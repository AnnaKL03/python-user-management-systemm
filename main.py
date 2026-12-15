
import gradio as gr

from ui.login_window import LoginWindow
from ui.user_window import UserWindow
from ui.admin_window import AdminWindow


def open_role_window(user):
    """Открытие интерфейса в зависимости от роли пользователя."""

    if user["role"] == "Администратор":
        return AdminWindow(user).create_interface()

    elif user["role"] == "Пользователь":
        return UserWindow(user).create_interface()

    else:
        return gr.Markdown("Доступ запрещён!")


def main():

    with gr.Blocks(title="Система авторизации") as app:

        gr.Markdown("# Система авторизации")

        with gr.Column() as login_container:

            username = gr.Textbox(
                label="Логин",
                placeholder="Введите логин"
            )

            password = gr.Textbox(
                label="Пароль",
                type="password",
                placeholder="Введите пароль"
            )

            login_button = gr.Button("Войти")

            message = gr.Markdown()

        role_container = gr.Column(visible=False)

        def login(login_value, password_value):

            # Проверка пользователя через LoginWindow
            user = LoginWindow.authenticate(
                login_value,
                password_value
            )

            if user:

                if user["role"] in ["Администратор", "Пользователь"]:
                    return (
                        gr.update(visible=False),
                        gr.update(visible=True),
                        open_role_window(user),
                        ""
                    )

            return (
                gr.update(visible=True),
                gr.update(visible=False),
                None,
                "Неверный логин или пароль!"
            )

        login_button.click(
            fn=login,
            inputs=[username, password],
            outputs=[
                login_container,
                role_container,
                role_container,
                message
            ]
        )

    app.launch(share=True)


if __name__ == "__main__":
    main()
