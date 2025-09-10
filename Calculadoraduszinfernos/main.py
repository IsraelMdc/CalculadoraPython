from typing import Union
from model.service.calculadora import *
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/vaimeufi")
async def root():
    return {"muito bom, nota": 2}

@app.get("/somar/{valor_1}/{valor_2}")
async def somar(valor_1:int,valor_2:int):
    calc= Calculadora()
    resultado = calc.somar(valor_1,valor_2)
    return {"o valor da soma é": resultado}

@app.get("/subtrair/{valor_1}/{valor_2}")
async def subtrair(valor_1:int,valor_2:int):
    calc= Calculadora()
    resultado = calc.subtrair(valor_1,valor_2)
    return {"o valor da soma é": resultado}

@app.get("/dividir/{valor_1}/{valor_2}")
async def dividir(valor_1:int,valor_2:int):
    calc= Calculadora()
    resultado = calc.dividir(valor_1,valor_2)
    return {"o valor da soma é": resultado}

@app.get("/multiplicar/{valor_1}/{valor_2}")
async def multiplicar(valor_1:int,valor_2:int):
    calc= Calculadora()
    resultado = calc.multiplicar(valor_1,valor_2)
    return {"o valor da soma é": resultado}