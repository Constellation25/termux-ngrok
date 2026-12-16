from fastapi import FastAPI
app=FastAPI(title='termux-ngrok')
@app.get('/api/health')
def h(): return {'status':'ok','node':'termux-ngrok'}
