from fastapi import FastAPI
from Schema.user_input import User
from fastapi.responses import JSONResponse
from model.predict import predict_output,MODEL_VERSION,model

app = FastAPI()


@app.get('/')
def home():
   return {'message':'Health Prediction API'}


@app.get('/health')
def health_check():
   return{
      'status':'OK',
      'version': MODEL_VERSION,
      'model_loaded': model is not None
   }

@app.post('/predict')
def predict_health(data: User):
   user_input={
      'Checkup': data.Checkup,
      'Exercise': data.Exercise,
      'Heart_Disease': data.Heart_Disease,
      'Depression': data.Depression,
      'Diabetes': data.Diabetes,
      'Arthritis': data.Arthritis,
      'Sex': data.Sex,
      'Age_Category': data.Age_Category,
      'Smoking_History': data.Smoking_History,
      'Alcohol_Consumption': data.Alcohol_Consumption,
      'Fruit_Consumption': data.Fruit_Consumption,
      'Green_Vegetables_Consumption': data.Green_Vegetables_Consumption,
      'FriedPotato_Consumption': data.FriedPotato_Consumption,
      'bmi': data.bmi,
      'Cancer': data.Cancer
   }

   try:
      prediction=predict_output(user_input)
      return JSONResponse(status_code=200,content={'response':prediction})
   except Exception as e:
      return JSONResponse(status_code=500,content={'error': str(e)})
   

