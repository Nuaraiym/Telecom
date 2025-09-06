from  fastapi import FastAPI
import uvicorn
from predict import telecom_router

telecom = FastAPI()
telecom.include_router(telecom_router)


if __name__ == '__main__':
    uvicorn.run(telecom,host='127.0.0.1',port=8001)