import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler,filters

import time
import replicate

from PIL import Image
import requests as req
from deep_translator import GoogleTranslator

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

logging.getLogger("httpx").setLevel(logging.WARNING)

 

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):




    await update.message.reply_text("سلام، به ربات ساخت تصویر آیولرن خوش آمدید، کافیست متن مورد نظر خود را به فارسی برایم ارسال کنید تا تصویر ساخته شده را برای شما بفرستم😍")
    # await context.bot.send_photo(chat_id=update.effective_chat.id,photo=open('1.jpg','rb'),caption='✅تصویر مورد نظر شما ارسال شد')

    # await context.bot.send_voice(chat_id=update.effective_chat.id,voice=open('voice1.ogg','rb'),caption='ویس تقدیم شما')


    # await context.bot.send_message(chat_id=update.effective_chat.id, text="سلام چطوری؟")



async def make_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text= update.message.text
    print(text)

    
    en = GoogleTranslator(source="auto", target="en").translate(text)
    prompt=en

    output = replicate.run(
    "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
    input={
        "width": 512,
        "height": 512,
        "prompt": prompt,
        "refine": "expert_ensemble_refiner",
        "scheduler": "K_EULER",
        "lora_scale": 0.6,
        "num_outputs": 1,
        "guidance_scale": 7.5,
        "apply_watermark": False,
        "high_noise_frac": 0.8,
        "negative_prompt": "",
        "prompt_strength": 0.8,
        "num_inference_steps": 25
    }
    )
    print(output)
    # img=Image.open(req.get(output[0],stream=True).raw)
    # img

    imageurl=output[0]

    await update.message.reply_photo(photo=imageurl)









application = ApplicationBuilder().token('کد ای پی آی ربات تلگرام خود را وارد کنید').build()
start_handler = CommandHandler('start' , start)
application.add_handler(start_handler)
# start_handler = CommandHandler('test' , test)
# application.add_handler(start_handler)

new_h= MessageHandler( filters.TEXT , make_image)
application.add_handler(new_h)




application.run_polling()


