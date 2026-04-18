import io

from fastapi import FastAPI, UploadFile, File

from parser_contract import llama_extract


app = FastAPI()


@app.post("/extract-data")
async def parser_contract(file: UploadFile = File(...)):
    content = await file.read()
    byte_io_file = io.BytesIO(content)
    byte_io_file.name = file.filename
    response = llama_extract(byte_io_file)
    return response
