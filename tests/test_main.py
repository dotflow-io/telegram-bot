import asyncio
from unittest.mock import AsyncMock, MagicMock

from main import start


def test_start_replies_with_the_chat_id():
    update = MagicMock()
    update.effective_chat.id = -100123
    context = MagicMock()
    context.bot.send_message = AsyncMock()

    asyncio.run(start(update, context))

    context.bot.send_message.assert_awaited_once_with(
        chat_id=-100123,
        text="-100123",
    )
