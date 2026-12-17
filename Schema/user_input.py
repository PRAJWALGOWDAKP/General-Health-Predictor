from pydantic import BaseModel, Field,computed_field
from typing import Annotated,Literal


class User(BaseModel):
    Checkup: Annotated[Literal['Within the past 2 years','Within the past year',
       '5 or more years ago', 'Within the past 5 years', 'Never'],Field(..., description="Checkup Of the Patient")]
    Exercise: Annotated[Literal['Yes', 'No'], Field(..., description="Exercise of the Patient")]
    Heart_Disease: Annotated[Literal['Yes', 'No'], Field(..., description="Heart Disease of the Patient")]
    Skin_Cancer: Annotated[Literal['Yes', 'No'], Field(..., description="Skin Cancer of the Patient")]
    Other_Cancer: Annotated[Literal['Yes', 'No'], Field(..., description="Other Cancer of the Patient")]
    Depression: Annotated[Literal['Yes', 'No'], Field(..., description="Depression of the Patient")]
    Diabetes: Annotated[Literal['No', 'Yes', 'No, pre-diabetes or borderline diabetes',
       'Yes, but female told only during pregnancy'], Field(..., description="Diabetes of the Patient")]
    Arthritis: Annotated[Literal['Yes', 'No'], Field(..., description="Arthritis of the Patient")]
    Sex: Annotated[Literal['Female', 'Male'], Field(..., description="Sex of the Patient")]
    Age_Category: Annotated[Literal['70-74', '60-64', '75-79', '80+', '65-69', '50-54', '45-49','18-24', '30-34', '55-59', '35-39', '40-44', '25-29'], Field(..., description="Age Category of the Patient")]
    Height_cm: Annotated[float, Field(...,alias="Height_(cm)", description="Height of the Patient in cm")]
    Weight_kg: Annotated[float, Field(..., alias="Weight_(kg)", description="Weight of the Patient in kg")]
    # BMI: Annotated[float, Field(..., description="BMI of the Patient")]
    Smoking_History: Annotated[Literal['Yes', 'No'], Field(..., description="Smoking History of the Patient")]
    Alcohol_Consumption: Annotated[float, Field(...,description="Alcohol Consumption of the Patient in drinks per month")]
    Fruit_Consumption: Annotated[float, Field(..., description="Fruit Consumption of the Patient in servings per month")]
    Green_Vegetables_Consumption: Annotated[float, Field(..., description="Green Vegetable Consumption of the Patient in servings per month")]
    FriedPotato_Consumption: Annotated[float, Field(..., description="Fried Potato Consumption of the Patient in servings per month")]

    @computed_field
    @property
    def bmi(self) -> float:
        height_m = self.Height_cm / 100
        return round(self.Weight_kg / (height_m ** 2), 2)


    @computed_field
    @property
    def Cancer(self) -> str:
        if self.Skin_Cancer == 'Yes' or self.Other_Cancer == 'Yes':
            return 'Yes'
        else:
            return 'No'

    






