from odoo import models, fields

class Users(models.Model):
    _inherit = "res.users"

    telegram_chat_id = fields.Char("Telegram Chat ID")

