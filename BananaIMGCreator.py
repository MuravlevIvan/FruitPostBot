from __future__ import annotations
import pathlib
from yandex_ai_studio_sdk import AIStudio
from dotenv import load_dotenv
import os

prompt = "киви в миске на столе в теплых тонах"

load_dotenv()
YANDEX_AUTH = os.getenv("YANDEX_AUTH")
YANDEX_FOLDER_ID = os.getenv("YANDEX_FOLDER_ID")

def main(prompt):
    sdk = AIStudio(
        folder_id=YANDEX_FOLDER_ID,
        auth=YANDEX_AUTH,
    )

    model = sdk.models.image_generation("yandex-art")

    # configuring model for all of future runs
    model = model.configure(width_ratio=1, height_ratio=1, seed=50)

    path = pathlib.Path("../SendFruitBot/image.jpeg")
    operation = model.run_deferred(prompt)
    result = operation.wait()
    path.write_bytes(result.image_bytes)

if __name__ == "__main__":
    main(prompt)