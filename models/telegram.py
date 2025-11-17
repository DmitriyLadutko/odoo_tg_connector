import requests
from odoo import models, exceptions


class TelegramSender(models.AbstractModel):
    _name = "telegram.sender"
    _description = "Telegram Sender"

    def send_message(self, user, text):
        if not user.telegram_chat_id:
            raise exceptions.UserError("User doesnt have telegram_chat_id")

        token = self.env["ir.config_parameter"].sudo().get_param(
            "telegram_simple.bot_token"
        )
        if not token:
            raise exceptions.UserError("Telegram Bot Token is empty")

        url = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = {
            "chat_id": user.telegram_chat_id,
            "text": text,
            "parse_mode": "HTML",
        }

        r = requests.post(url, json=payload, timeout=10)
        return r.json()
