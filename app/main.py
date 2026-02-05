from fastapi import FastAPI, Depends
from connection import get_db, ping_db_health
import json
from dal import *
import os


COLLECTION = 'employees'
FILE_PATH = './employee_data_advanced.json'

app = FastAPI()


async def lifespan(app: FastAPI):

    ping_db_health()
    db = get_db()

    if db[COLLECTION].count_documents({}) == 0:
        if os.path.exists(FILE_PATH):
            with open(FILE_PATH) as file:
                data = json.load(file)
                db[COLLECTION].insert_many(data)
        else:
            print('Data file not found')

    yield


app = FastAPI(lifespan=lifespan)


@app.get('/')
def root():
    return {
        'mess': 'ok'
    }


@app.get('/employees/engineering/high-salary')
def task1(db=Depends(get_db)):
    docs = get_engineering_high_salary_employees(db[COLLECTION])

    return list(docs)

@app.get('/employees/by-age-and-role')
def task2(db=Depends(get_db)):
    docs = get_employees_by_age_and_role(db[COLLECTION])
    
    return list(docs)


@app.get('/employees/top-seniority')
def task3(db=Depends(get_db)):
    docs = get_top_seniority_employees_excluding_hr(db[COLLECTION])

    return list(docs)

@app.get('/employees/age-or-seniority')
def task4(db=Depends(get_db)):
    docs = get_employees_by_age_or_seniority(db[COLLECTION])

    return list(docs)
    
@app.get('/employees/managers/excluding-departments')
def task5(db=Depends(get_db)):
    docs = get_managers_excluding_departments(db[COLLECTION])

    return list(docs)

@app.get('/employees/by-lastname-and-age')
def task6(db=Depends(get_db)):
    docs = get_employees_by_lastname_and_age(db[COLLECTION])

    return list(docs)

    
if __name__ == '__main__':
    import uvicorn
    uvicorn.run('main:app', host='127.0.0.1', port=8000, reload=True)
    
    