from fastapi import FastAPI
from pydantic import BaseModel
from src.predict import predict

app = FastAPI()

class InputData(BaseModel):
    site_area: float
    structure_type: str
    water_consumption: float
    recycling_rate: float
    utilisation_rate: float
    air_quality_index: float
    issue_resolution_time: float
    resident_count: float

@app.get("/")
def home():
    return {"message": "Electricity Cost Prediction API"}

@app.post("/predict")
def get_prediction(data: InputData):

    input_dict = {
        "site area": data.site_area,
        "structure type": data.structure_type,
        "water consumption": data.water_consumption,
        "recycling rate": data.recycling_rate,
        "utilisation rate": data.utilisation_rate,
        "air qality index": data.air_quality_index,
        "issue reolution time": data.issue_resolution_time,
        "resident count": data.resident_count,
    }

    result = predict(input_dict)

    return {"predicted_cost": result}
