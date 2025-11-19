from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

languages = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="UZ", callback_data='uz'),
            InlineKeyboardButton(text="EN󠁢󠁥󠁮󠁧", callback_data='en')
        ]
    ]
)
courses = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Python", callback_data="python"),
        InlineKeyboardButton(text="Java", callback_data="java"),
    ],
    [
        InlineKeyboardButton(text="NodeJS", callback_data="nodejs"),
        InlineKeyboardButton(text="C++", callback_data="c++"),
    ],
])