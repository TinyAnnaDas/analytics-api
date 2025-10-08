# pip install python-decouple
# Python being able to call the SQLTable - that is the connection - the database engine does it
from decouple import config as decouple_config


DATABASE_URL = decouple_config('DATABASE_URL', default="")

