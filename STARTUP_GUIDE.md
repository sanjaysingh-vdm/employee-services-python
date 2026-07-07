# How to Start the Employee Management API

There are multiple ways to start the application. Choose the method that works best for you:

---

## Method 1: Using Batch File (Windows) - EASIEST

1. Open File Explorer
2. Navigate to `F:\Python-Learning\employee-app`
3. **Double-click** `start.bat`

The server will start automatically in a new terminal window.

---

## Method 2: Using PowerShell Script

1. **Open PowerShell**
2. Run this command:
```powershell
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
F:\Python-Learning\employee-app\start.ps1
```

---

## Method 3: Manual - Command Prompt (CMD)

1. **Open Command Prompt**
2. Run these commands:
```cmd
cd F:\Python-Learning\employee-app
python run.py
```

---

## Method 4: Manual - PowerShell

1. **Open PowerShell**
2. Run these commands:
```powershell
cd F:\Python-Learning\employee-app
python run.py
```

---

## Method 5: Using Windows Terminal (Recommended)

1. **Open Windows Terminal**
2. In the terminal, run:
```powershell
cd F:\Python-Learning\employee-app
python run.py
```

---

## Verification

Once started, you should see output like:
```
============================================================
Employee Management API
============================================================
Starting server on http://0.0.0.0:8000
API Documentation: http://localhost:8000/docs
============================================================

INFO:     Started server process [XXXX]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

---

## Access the API

Once running, open your browser and go to:

- **API Documentation**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

---

## Stop the Server

Press `CTRL+C` in the terminal where the server is running.

---

## Troubleshooting

### Issue: "Python is not recognized"
**Solution:** Add Python to your PATH or use the full path to python.exe

### Issue: "ModuleNotFoundError"
**Solution:** Make sure you're in the `employee-app` directory:
```
cd F:\Python-Learning\employee-app
```

### Issue: "Port 8000 already in use"
**Solution:** Kill the process using port 8000:
```powershell
# PowerShell
Stop-Process -Id (Get-NetTCPConnection -LocalPort 8000).OwningProcess -Force

# Or restart your computer
```

### Issue: "Database connection failed"
**Solution:** 
1. Ensure MySQL is running
2. Check `.env` file for correct credentials
3. Run `python setup_database.py` to create the database

---

## Quick Reference

| Method | Command |
|--------|---------|
| **Batch File** | Double-click `start.bat` |
| **PowerShell** | `python run.py` |
| **CMD** | `cd app-dir && python run.py` |
| **Windows Terminal** | `python run.py` |

---

## File Locations

```
F:\Python-Learning\employee-app\
├── start.bat          ← Double-click to start
├── start.ps1          ← PowerShell startup script
├── run.py             ← Main startup script
├── app/
│   └── main.py        ← FastAPI application
├── .env               ← Database configuration
└── requirements.txt   ← Dependencies
```

---

That's it! Pick any method above and your API will be running in seconds. 🚀
