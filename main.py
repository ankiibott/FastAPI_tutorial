from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def index():
    return {'data':'Blog List'}


#dynamic routing 
@app.get('/blog/{id}')
def show(id):
    #fetch blog with id = id
    return {'data': id}

@app.get('/blog/{id}/comments')
def comment(id):
    #fetch comments of blog with id = id 
    return {'data':{'1','2'}}