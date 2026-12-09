
#* Define Schema of Expected Outputs 

from pydantic import BaseModel
from .RequestSchemas import URL


class Response(URL):
    ...