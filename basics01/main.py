from fastapi import FastAPI
# An instance of fastapi
app = FastAPI()
# Defining the first route
@app.get("/"):
    def read_root():
        return {"message":"welcome to your first endpoint"}
