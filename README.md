# Telegram Simple Module

A minimal Odoo module for sending Telegram messages to system users.

## Features

- Stores the bot token in Odoo system parameters (`ir.config_parameter`)
- Stores `telegram_chat_id` on `res.users`
- Simple API for sending messages:

  ```python
  env["telegram.sender"].send_message(user, "text")
  ```