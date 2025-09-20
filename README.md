# Resto Recommender Example (Python OOP & Django REST API)

This project provides a content-based restaurant recommendation API, using Python's OOP principles and Django REST framework.

## Features
- Object-oriented recommender engine (`ContentBasedRecommender`)
- REST API endpoint: `/api/resto_recommend/?resto_name=NAME&top_n=10`
- Easily extensible for other algorithms (KNN, etc.)

## How to run
1. Install dependencies:
    ```
    pip install -r requirements.txt
    ```
2. Place your `restodata_list.csv` in the project root.
3. Run Django server:
    ```
    python manage.py runserver
    ```
4. Request recommendations via API:
    ```
    GET /api/resto_recommend/?resto_name=HwangsoGopchang&top_n=10
    ```

## Stack
- Python 3.x
- Django + Django REST Framework
- Pandas, scikit-learn

## Author
Seongeun Heo (CastleSilver)