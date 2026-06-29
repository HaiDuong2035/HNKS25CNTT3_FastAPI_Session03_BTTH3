from fastapi import FastAPI

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": True
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": False
    }
]

app = FastAPI()

@app.get('/books/statistics')
def books_statistics():
    available_books = 0
    borrowed_books = 0
    for book in books:
        if book['is_available']:
            available_books += 1
        else:
            borrowed_books += 1
    return {'data': {'total_books': len(books), 'available_books': available_books, 'borrowed_books': borrowed_books}}

@app.get('/books/latest')
def books_lastest():
    if not books:
        return {'message': 'No books available'}
    max_year = books[0]['year']
    max_index = 0
    for i, book in enumerate(books):
        if book['year'] > max_year:
            max_index = i
    return {'data': books[max_index]}

@app.get('/books/categories')
def books_categories():
    cat_list = []
    for book in books:
        if book['category'] not in cat_list:
            cat_list.append(book['category'])
    return {'data': cat_list}