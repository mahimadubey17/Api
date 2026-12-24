from fastapi import FastAPI

app = FastAPI() #instance of FastAPI created

"""
path opration or route
This specific path operation is made of 
2 components:
    -> function : async def root() 
    -> decorator : @app.get("/")
"""
@app.get("/")
async def root():
    return {"message" : "Hello World"}
