from pydantic import BaseModel


class HouseSchema(BaseModel):
    GrLivArea:int
    YearBuilt:int
    GarageCars:int
    TotalBsmtSF:int
    FullBath:int
    OverallQual:int
    Neighborhood:str

class PersonShema(BaseModel):
    p_class:int
    gender:str
    age:int
    sib_sb:int
    parch:int
    fare:float
    embarked:str


class StudentShema(BaseModel):
    gender:str
    race_ethnicity:str
    parental:str
    lunch:str
    test:str
    math_score:int
    reading_score:int

class BankSchema (BaseModel):
    person_age: float
    person_gender: str
    person_education: str
    person_income: float
    person_emp_exp: int
    person_home_ownership: str
    loan_amnt: float
    loan_intent: str
    loan_int_rate: float
    loan_percent_income: float
    cb_person_cred_hist_length: float
    credit_score: int
    previous_loan_defaults_on_file: str

class AvocadoSchema(BaseModel):
    firmness: float
    hue: int
    saturation:int
    brightness:int
    sound_db:int
    weight_g:int
    size_cm3:int
    color_category:str


class DiabetesSchema(BaseModel):
    pregnancies:int
    glucose:int
    bloodPressure:int
    skinThickness:int
    insulin:int
    BMI:float
    diabetesPedigreeFunction:float
    age:int

