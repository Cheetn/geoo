C:\Users\CTN\Downloads\NTUGuessr-main\NTUGuessr-main
venv\Scripts\activate
python -m pip install --upgrade pip
pip install --upgrade setuptools wheel
cd Backend
pip install -r requirements.txt
uvicorn main:app --reload

cd C:\Users\CTN\Downloads\NTUGuessr-main\NTUGuessr-main\Frontend
npm install
npm run dev


cd C:\Users\CTN\Downloads\NTUGuessr-main\NTUGuessr-main\Backend
..\venv\Scripts\activate
uvicorn main:app --reload
cd C:\Users\CTN\Downloads\NTUGuessr-main\NTUGuessr-main\Frontend
npm run dev
http://localhost:5173
npm run dev -- --host

C:\Users\CTN\Downloads\NTUGuessr-main\NTUGuessr-main\Frontend\src\components\CampusMap.jsx
      center={[1.3483, 103.6831]}