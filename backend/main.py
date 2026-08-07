from fastapi import FastAPI ##  we are importing the fastapi class from the FastAPI package 

app = FastAPI(title="Sentinel AI") # this creates our fastapi app instance and we can name the instance, we are telling it to create a web app called sentinel AI

@app.get("/health") # we are defining a HTTP GEt endpoint, so when someone send localhost:8000/health check, fastapi knows which python function should handle it
def health_check():   # this is func which gets executed when /health is called 

    return{      # the response 
        "status":"healthy",
        "service":"sentinel-ai-backend"
    }
