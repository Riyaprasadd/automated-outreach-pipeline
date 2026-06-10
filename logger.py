# logger.py

from datetime import datetime

def log(message):

    with open("pipeline.log", "a") as file:

        file.write(
            f"{datetime.now()} : {message}\n"
        )