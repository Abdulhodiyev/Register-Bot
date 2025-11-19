from aiogram import Router, F
from aiogram.enums import ContentType
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove

from keyboards.default import phone_number
from keyboards.inline import languages, courses
from states.register import RegisterState
from utils import is_registered, save_user

router = Router()


@router.message(F.text == "/start")
async def start_handler(message: Message, state: FSMContext):
    text = "Tilni tanlang\nSelect the language"
    await message.answer(text=text, reply_markup=languages)
    await state.set_state(RegisterState.language)


@router.callback_query(RegisterState.language)
async def language_handler(call: CallbackQuery, state: FSMContext):
    await state.update_data(language=call.data)

    if call.data == "en":
        text = "Please select a course"
    else:
        text = "Iltimos kursni tanlang"
    await call.message.answer(text=text, reply_markup=courses)
    await state.set_state(RegisterState.course)


@router.callback_query(RegisterState.course)
async def course_handler(call: CallbackQuery, state: FSMContext):
    course = call.data
    await state.update_data(course=course)

    data = await state.get_data()
    lang = data.get('language')

    if is_registered(user_id=call.from_user.id, course=course):
        await call.message.answer(
            text="You are already registered for this course." if lang == "en" else
                 "Siz allaqachon bu kursga ro‘yhatdan o'tgansiz"
        )
        await state.clear()
        return

    if lang == "en":
        text = "Please enter your full name"
    else:
        text = "Iltimos to‘liq ismingizni kiriting"
    await call.message.answer(text=text)
    await state.set_state(RegisterState.full_name)


@router.message(RegisterState.full_name)
async def full_name_handler(message: Message, state: FSMContext):
    await state.update_data(full_name=message.text)

    data = await state.get_data()
    lang = data.get('language')
    if lang == "en":
        text = "Please enter your phone number"
    else:
        text = "Iltimos telefon raqamingizni kiriting"
    await message.answer(text=text, reply_markup=phone_number)
    await state.set_state(RegisterState.phone_number)


@router.message(RegisterState.phone_number, F.content_type == ContentType.CONTACT)
async def phone_number_handler(message: Message, state: FSMContext):
    await state.update_data(phone_number=message.contact.phone_number)

    data = await state.get_data()
    lang = data.get('language')
    if lang == "en":
        text = "Please enter your age"
    else:
        text = "Iltimos yoshingizni kiriting"
    await message.answer(text=text, reply_markup=ReplyKeyboardRemove())
    await state.set_state(RegisterState.age)


@router.message(RegisterState.age)
async def age_handler(message: Message, state: FSMContext):
    await state.update_data(age=message.text)

    data = await state.get_data()
    data["user_id"] = message.from_user.id

    save_user(data)

    lang = data.get('language')
    if lang == "en":
        text = "Successfully registered"
    else:
        text = "Muvaffaqiyatli ro'yhatdan o'tdingiz"
    await message.answer(text=text)
    await state.clear()
