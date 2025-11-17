from odoo import models, fields


class TelegramConfig(models.TransientModel):
    _inherit = "res.config.settings"

    telegram_bot_token = fields.Char("Telegram Bot Token")

    def set_values(self):
        super().set_values()
        self.env["ir.config_parameter"].sudo().set_param(
            "telegram_simple.bot_token",
            self.telegram_bot_token or ""
        )

    def get_values(self):
        res = super().get_values()
        icp = self.env["ir.config_parameter"].sudo()
        res.update(
            telegram_bot_token=icp.get_param("telegram_simple.bot_token", "")
        )
        return res
