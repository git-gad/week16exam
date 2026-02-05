def get_engineering_high_salary_employees(coll):
    docs = coll.find({'salary': {'$gt': 65000}, 'job_role.department': 'Engineering'},
                     {'_id': 0,'employee_id': 1, 'name': 1, 'salary': 1})
    
    return docs


def get_employees_by_age_and_role(coll):
    docs = coll.find({'age': {'$gte': 30,'$lte': 45},
                      'job_role.title': {'$in': ['Specialist', 'Engineer']}},
                     {'_id': 0})

    return docs

def get_top_seniority_employees_excluding_hr(coll):
    docs = coll.find({'job_role.department': {'$ne': 'HR'}}, {'_id': 0})
    
    return docs


def get_employees_by_age_or_seniority(coll):
    docs = coll.find({'$or': [{'age': {'$gt': 50}}, {'years_at_company': {'$lt': 3}}]}, 
                     {'_id': 0, 'employee_id': 1, 'name': 1, 'age': 1, 'years_at_company': 1})
    
    return docs

def get_managers_excluding_departments(coll):
    docs = coll.find({'job_role.title': 'Manager', 
                      'job_role.department': {'$nin': ['Sales', 'Marketing']}},
                     {'_id': 0})
    
    return docs


def get_employees_by_lastname_and_age(coll):
    docs = coll.find({'age': {'$lt': 35}, 'name': {'$regex': '(Wright|Nelson)$'}},
                     {'_id': 0, 'name': 1, 'age': 1, 'job_role.department': 1})
    
    return docs

























