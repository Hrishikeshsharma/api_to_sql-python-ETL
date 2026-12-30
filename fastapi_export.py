from fastapi import FastAPI, HTTPException
import json

app = FastAPI()

with open('./outputs/cleaned_ads.json', encoding='UTF-8') as file:
    data = json.load(file)

@app.get("/jobAds") # Get all job Ads
def post_data(offset: int = 0, limit: int = 0):
    
    sliced_data = data[offset: offset + limit]
    return {"status":"Success",
            "count":len(data),
            "offset":offset,
            "limit":limit,
            "results":sliced_data}

@app.get("/jobs/stateWise/{state}") # get all state with the passed function parameter
def state_wise(state: str) -> dict:
    state_array = []
    state = state.capitalize() #since all states in the records are in capitalized format
    for record in data:
        if record['state'] == state:
            state_array.append(record)
    if not state_array:
        raise HTTPException(status_code=404, detail='State not found')
    return {"Status":"Success",
            "count":len(state_array),
            "results":state_array}

@app.get("/jobs/city/{city}") # get all state with the passed function parameter
def state_wise(city: str) -> dict:
    city_array = []
    city = city.capitalize() #since all states in the records are in capitalized format
    for record in data:
        if record['city'] == city:
            city_array.append(record)     
    if not city_array:
        raise HTTPException(status_code=404, detail='City not found')
    return {"Status":"Success",
            "count":len(city_array),
            "results":city_array}
